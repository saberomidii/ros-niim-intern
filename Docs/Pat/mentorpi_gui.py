import subprocess
import tkinter as tk
import threading
import re
import base64
from tkinter import messagebox, ttk

MAX_SPEED = 0.1
drive_speed = -0.4
turn_speed = 0.6
controller_enabled = False
controller_process = None
pressed_keys = set()
current_linear = 0.0
current_angular = 0.0
release_jobs = {}

ROBOT_IP = "192.168.149.1"
ROBOT_USER = "pi"
CONTAINER = "adb8"
SSH_OPTIONS = [
	"-o", "ConnectTimeout=3",
        "-o", "BatchMode=yes",
        "-o", "ControlMaster=auto",
        "-o", "ControlPersist=60",
        "-o", "ControlPath=/tmp/mentorpi-ssh",
]

START_COMMAND = f"""
docker exec -d -u ubuntu -w /home/ubuntu {CONTAINER} bash -lc '
source /opt/ros/humble/setup.bash &&
source /home/ubuntu/third_party_ros2/third_party_ws/install/setup.bash &&
source /home/ubuntu/ros2_ws/install/setup.bash &&
exec ros2 run ellipse_controller ellipse
'
"""

STOP_COMMAND = f"""
docker exec -u ubuntu -w /home/ubuntu {CONTAINER} bash -lc '
pkill -INT -f "[e]llipse_controller.*ellipse" 2>/dev/null || true
echo "Ellipse stopped"
'
"""

EMERGENCY_STOP_COMMAND = STOP_COMMAND

SPEED_COMMAND = f"""
docker exec -u ubuntu -w /home/ubuntu {CONTAINER} bash -lc '
source /opt/ros/humble/setup.bash &&
source /home/ubuntu/third_party_ros2/third_party_ws/install/setup.bash &&
source /home/ubuntu/ros2_ws/install/setup.bash &&
timeout 4 ros2 topic echo --once /controller/cmd_vel geometry_msgs/msg/Twist --field linear.x 
'
"""
def send_velocity(linear_x, angular_z):
	global controller_process
	if controller_process is None or controller_process.poll() is not None:
		controller_process = None
		start_controller_process()
	try:
		controller_process.stdin.write(f"{linear_x} {angular_z}\n")
		controller_process.stdin.flush()
	except (BrokenPipeError, AttributeError):
		controller_process = None	

def send_stop_once():
	command = f"""docker exec -u ubuntu -w /home/ubuntu {CONTAINER} bash -lc '
source /opt/ros/humble/setup.bash &&
source /home/ubuntu/third_party_ros2/third_party_ws/install/setup.bash &&
source /home/ubuntu/ros2_ws/install/setup.bash &&
timeout 2s ros2 topic pub --once --wait-matching-subscriptions 0 /controller/cmd_vel geometry_msgs/msg/Twist "{{linear: {{x:  0.0, y: 0.0, z: 0.0}}, angular: {{x: 0.0, y: 0.0, z: 0.0}}}}"
'
"""
	subprocess.Popen(["ssh", *SSH_OPTIONS, f"{ROBOT_USER}@{ROBOT_IP}", command], stdout=None, stderr=None, text=True)

def start_controller_process():
	global controller_process
	if controller_process is not None and controller_process.poll() is None: return

	command = f"""docker exec -i -u ubuntu -w /home/ubuntu {CONTAINER} bash -lc '
source /opt/ros/humble/setup.bash &&
source /home/ubuntu/third_party_ros2/third_party_ws/install/setup.bash &&
source /home/ubuntu/ros2_ws/install/setup.bash &&
python3 -u /home/ubuntu/gui_controller.py
'"""

	controller_process = subprocess.Popen(["ssh", "-T", "-o", "ConnectTimeout=3", "-o", "BatchMode=yes", f"{ROBOT_USER}@{ROBOT_IP}", command], stdin=subprocess.PIPE, stdout=None, stderr=None, text=True, bufsize=1)	

def stop_controller_process():
	global controller_process
	if controller_process is None: return
	try:
		controller_process.stdin.write("0.0 0.0\n")
		controller_process.stdin.flush()
	except (BrokenPipeError, AttributeError):
		pass
	try:
		controller_process.terminate()
		controller_process.wait(timeout=2)
	except subprocess.TimeoutExpired:
		controller_process.kill()
		controller_process.wait()
	finally:
		controller_process = None

def publish():
	try:
		subprocess.run(
			[
				"ssh", 
                                "-o", 
                                "ConnectTimeout=3", 
                                "-o",
                                "BatchMode=yes", 
                                f"{ROBOT_USER}@{ROBOT_IP}", 
                                SPEED_COMMAND
                        ], 
                        capture_output=True, 
                        text=True, 
                        timeout=5
                )
	except Exception as error:
		print("Controller command error: ", error)
	threading.Thread(target=publish, daemon=True).start()

def calculate_controller_velocity():
	if not controller_enabled:
		return
	linear = 0.0
	angular = 0.0

	if "w" in pressed_keys or "up" in pressed_keys:
		linear = -speed_slider.get()
	if "s" in pressed_keys or "down" in pressed_keys:
                linear = speed_slider.get()
	if "a" in pressed_keys or "left" in pressed_keys:
		angular = -turn_speed
	if "d" in pressed_keys or "right" in pressed_keys:
                angular = turn_speed

	send_velocity(linear, angular)

	controller_speed_label.config(text=f"Drive: {linear:.2f} m/s	Turn: {angular:.2f} rad/s")

def key_pressed(event):
	if not controller_enabled: return

	key = event.keysym.lower()
	valid_keys = { "w", "a", "s", "d", "up", "down", "left", "right"}

	if key in release_jobs:
		root.after_cancel(release_jobs[key])
		del release_jobs[key]

	if key in pressed_keys: return

	pressed_keys.add(key)
	calculate_controller_velocity()

def key_released(event):
	key = event.keysym.lower()
	if key not in pressed_keys: return
	if key in release_jobs: root.after_cancel(release_jobs[key])
	release_jobs[key] = root.after(100, lambda k=key: finish_key_release(k))

def finish_key_release(key):
	release_jobs.pop(key, None)
	if key not in pressed_keys: return
	pressed_keys.remove(key)

	if pressed_keys:
		calculate_controller_velocity()
	else:
		send_velocity(0.0, 0.0)
	controller_speed_label.config(text="Drive: 0.00 m/s	Turn: 0.00 rad/s")

def enable_controller_mode():
	global controller_enabled

	controller_enabled = True
	pressed_keys.clear()

	threading.Thread(target=lambda: run_remote(STOP_COMMAND), daemon=True).start()
	start_controller_process()
	controller_button.config(text="Disable Controller Mode", bg="orange")
	status_label.config(text="Status: Controller mode enabled")
	root.focus_force()

def disable_controller_mode():
	global controller_enabled

	controller_enabled = False
	pressed_keys.clear()
	send_velocity(0.0, 0.0)
	stop_controller_process()

	controller_button.config(text="Enable Controller Mode", bg=default_button_bg)
	controller_speed_label.config(text="Drive: 0.00 m/s	Turn: 0.00 rad/s")
	status_label.config(text="Status: Controller mode disabled")

def toggle_controller_mode():
	if controller_enabled: disable_controller_mode()
	else: enable_controller_mode()

def run_remote(command):
	try:
		result = subprocess.run(["ssh", f"{ROBOT_USER}@{ROBOT_IP}", command], 
		capture_output = True,
		text = True,
		timeout = 10	)

		if result.returncode != 0:
			raise RuntimeError(result.stderr.strip() or "Remote command failed")
		return True
	except Exception as error:
		messagebox.showerror("MentorPi Error", str(error))
		return False

def start_ellipse():
	if run_remote(START_COMMAND):
		status_label.config(text="Status: Ellipse running") 


def stop_ellipse(): 
        if run_remote(STOP_COMMAND): 
                status_label.config(text="Status: Ellipse stopped")

def emergency_stop(): 
	global controller_enabled
	controller_enabled = False
	pressed_keys.clear()
	send_velocity(0.0, 0.0)
	stop_controller_process()
	threading.Thread(target=lambda: run_remote(EMERGENCY_STOP_COMMAND), daemon=True).start()
	status_label.config(text="Status: EMERGENCY STOP") 

root = tk.Tk()

def update_speed_display(speed):
	magnitude = abs(speed)
	speed_label.config(text=f"{speed:.3f} m/s")
	speed_bar.configure(maximum=MAX_SPEED, value=min(magnitude, MAX_SPEED))

def read_robot_speed():
	try:
		result = subprocess.run(
			[
				"ssh", 
				"-o", 
				"ConnectTimeout=3", 
				"-o",
				"BatchMode=yes", 
				f"{ROBOT_USER}@{ROBOT_IP}", 
				SPEED_COMMAND
			], 
			capture_output=True, 
			text=True, 
			timeout=8
		)
		match = re.search(r"[-+]?(?:\d+\.\d+|\d+)", result.stdout)
		speed = float(match.group()) if match else 0.0
		root.after(0, update_speed_display, speed)
	except Exception as error:
		print("Speed reader error:", repr(error))
		root.after(0, update_speed_display, 0.0)
	root.after(100, begin_speed_update)

def begin_speed_update():
	thread = threading.Thread(target=read_robot_speed, daemon=True).start()

def increase_speed(): 
	global drive_speed
	drive_speed -= 0.05
	drive_speed = max(drive_speed, -0.5)
	speed_label.config(text=f"Drive Speed: {abs(drive_speed):.2f} m/s")

def derease_speed():
	global drive_speed
	drive_speed += 0.05
	drive_speed = max(drive_speed, 0.5)
	speed_label.config(text=f"Drive Speed: {abs(drive_speed):.2f} m/s")

#Titles and Labels
root.title("MentorPi Controller")
root.geometry("500x720")

title_label = tk.Label(root, text="MentorPi Control Panel", font=("Arial", 20, "bold"))
title_label.pack(pady=20)

status_label = tk.Label(root, text="Status: Ready", font=("Arial", 12))
status_label.pack(pady=10)

speed_title = tk.Label(root, text="Current Speed", font=("Arial", 12, "bold"))
speed_title.pack(pady=(10, 3))
speed_label = tk.Label(root, text="0.000 m/s", font=("Arial", 12))
speed_label.pack()
speed_bar = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate", maximum=MAX_SPEED)
speed_bar.pack(pady=(5, 15))

#Buttons
controller_title = tk.Label(root, text="Keyboard Controller", font=("Arial", 12, "bold"))
controller_title.pack(pady=(10, 3))
controller_instructions = tk.Label(root, text="WASD or Arrow Keys", font=("Arial", 10))
controller_instructions.pack()
controller_speed_label = tk.Label(root, text="Drive: 0.00 m/s	Turn: 0.00 rad/s", font=("Arial", 10))
controller_speed_label.pack(pady=4)
controller_button = tk.Button(root, text="Enable Controller Mode", command=toggle_controller_mode, width=24, height=2)
default_button_bg = controller_button.cget("bg")
controller_button.pack(pady=8)

speed_label = tk.Label(root, text=f"Drive Speed: {abs(drive_speed):.2f} m/s", font=("Arial", 10))
speed_label.pack(pady=5)
speed_slider = tk.Scale(root, from_=0.05, to=0.5, resolution=0.05, orient=tk.HORIZONTAL, length=200, label="Drive Speed (m/s)")
speed_slider.set(-0.2)
speed_slider.pack(pady=5)

start_button = tk.Button(root, text="Start Ellipse", command=start_ellipse, width=20, height=2)
start_button.pack(pady=8)
stop_button = tk.Button(root, text="Stop Ellipse", command=stop_ellipse, width=20, height=2)
stop_button.pack(pady=8)

emergency_button = tk.Button(root, text="EMERGENCY STOP", command=emergency_stop, width=20, height=2, bg="red", fg="white", font=("arial", 11, "bold"))
emergency_button.pack(pady=12)

root.bind("<KeyPress>", key_pressed)
root.bind("<KeyRelease>", key_released)
begin_speed_update()
root.mainloop()
