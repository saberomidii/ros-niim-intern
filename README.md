# ros-niim-intern

This repository documents our NIIM summer internship robot car project.

The objective of this project is to develop foundational skills in GitHub, ROS2, Python, and robot programming. We will utilize a small ROS2 race car to practice sensor integration, implement simple programs, and experiment with basic autonomous driving concepts.

Throughout the project, Jimmy and Pat will maintain their notes, reports, and code in individual folders. Saber will use a separate folder to organize weekly plans, mentoring notes, and project updates.

The initial objective is to maintain a simple and realistic project scope. Achieving basic robotic tasks, such as safe movement, obstacle avoidance, or simple path following, will be considered a successful outcome. Subsequently, the project may be enhanced by incorporating advanced control methods, route planning, simultaneous localization and mapping (SLAM), and Vicon system integration.

## Main Goals

1. Learn the basics of GitHub, ROS2, and Python programming.
2. Set up the race car platform and understand how to connect to it using a laptop.
3. Learn how to use the ROS2 interface to communicate with the race car.
4. Read simple sensor data from the robot, like LiDAR, camera, or movement data.
5. Write simple Python/ROS2 programs to control the race car.
6. Complete an easy, practical task with the race car, such as moving safely, stopping before obstacles, avoiding obstacles, or following a simple path.
7. Keep notes, documentation, weekly progress, and code organized in GitHub.
8. Build a base so we can later add more advanced control methods, path planning, SLAM, and Vicon system connection.


## Students

The Interns working on this project are:

* Jimmy
* Pat

Mentor: Saber Omidi

## Six-Week Plan

| Week | Main Topic                     | Saber's Tasks                                                                                                                                                                                                             | Jimmy's Tasks                                           | Pat's Tasks                                                                                                                                                                | Date            |
| ---- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- |
| 1    | Basics                         | Review their reports by the end of the week                                                                                                                                                                               | Learn the basics of Python and GitHub                   | Learn the basics of ROS 2                                                                                                                                                  | Jun 29 – Jul 2  |
| 2    | Software Connections           | Teach basic Python concepts and explain the connection between Gazebo and ROS 2                                                                                                                                           | Study different ROS 2 versions and write a short report | Write basic Python code for a proportional controller                                                                                                                      | Jul 6 – Jul 10  |
| 3    | Physics Engine and PID Control | Teach the basic concepts of control systems, including open-loop and closed-loop control, setpoints, tracking error, proportional control, and PID control. Review Pat’s Python code and Gazebo/ROS 2 simulation results. | ---------------                             | Implement and test a Python PID controller. Run simple scenarios in Gazebo using ROS 2, send commands to the simulated robot, read ROS 2 topics, and document the results. | Jul 13 – Jul 17 |
| 4    |  Hardware Connection                            | Take care more about documenting like reports, vidoes, code, picture, figures.                                                                                                                                                                                                                        | ---                                                    | ROS 2 commands to make the physical car follow an elliptical path. Record the commands, test results, and observed behavior                                                                                                                                                                         | Jul 20 – Jul 24 |
| 5    | Experiment and Presentation                            |                                                                                                                                                                                                                        | ---                                                     | Experiment and minimal interface                                                                                                                                                                        | Jul 27 – Jul 31 |
| 6    | Presentation                            |                                                                                                                                                                                                                        | ---                                                     | Presentation- Final Report                                                                                                                                                                        | Aug 3 – Aug 7   |



## TO DO

1. Create files in your own directory and write down what you learned during the first week.
2. Install Git in the terminal and practice `push` and `pull` on your local machine.
3. Install ROS 2 on your machine.
4. Practice basic ROS 2 commands such as `ros2 topic list`, `ros2 node list`, and `ros2 topic echo`.
5. Learn about the ROS 2 `turtlesim` package and run a simple example to move the turtle.
6. Learn the main ROS 2 concepts: nodes, topics, services, parameters, and actions.
7. Create an elliptical trajectory using `turtlesim`.
8. Work with the Jazzy version of ROS 2.
9. Learn about Gazebo and install the Gazebo integration packages for ROS 2 Jazzy.
10. Run a minimal Gazebo example with ROS 2 Jazzy and practice sending simple commands to the simulated robot.
11. Using a PID Controller and playing with gains to remove the steady-state error.
12. Run different scenarios with Gazebo, such as pointwise tracking.
13. Connect the Car to the laptop terminal and use a simple command to go left, right, up, down.
14. Define some events, like emergency brake. 



## Repository Structure
```text
ros-niim-intern/
  README.md
  Docs/
    Saber/  
      README.md
    Jimmy/
      README.md
    Pat/
      README.md
```


