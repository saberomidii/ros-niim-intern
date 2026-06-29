# ros-niim-intern

ROS2 and Python-based race car project for the NIIM summer internship.

This repository is created to organize our summer race car project. The main goal is to help students learn GitHub, ROS2, Python programming, robot setup, sensor data collection, and basic autonomous driving using a ROS2-based race car platform.

The project will start with simple tasks, such as understanding GitHub, learning basic ROS2 commands, connecting to the robot, reading sensor data, and writing simple Python programs. After that, we will gradually move toward more advanced tasks, such as LiDAR-based obstacle avoidance, path following, autonomous driving, and future control or path-planning algorithm development.

The robot platform will include an onboard Raspberry Pi, but we will also use a laptop as the main development tool. The laptop will be used to write programs, connect to the robot, run and debug ROS2 programs, and view robot data. If the students have their own laptops, they can use them to write and test their code.

The first six-week goal is not to build a perfect autonomous race car. Even completing a simple working mission, such as driving forward safely, avoiding obstacles using LiDAR, or following a basic path, would be a great result. After the first working demo, we can continue improving the platform by adding more advanced control algorithms, path-planning methods, SLAM, and additional sensors such as Vicon motion capture.

## Main Goals

* Learn GitHub basics
* Learn ROS2 basics
* Learn Python programming for robotics
* Set up and test the race car platform
* Read and understand LiDAR, camera, and odometry data
* Write simple ROS2 nodes
* Complete a basic autonomous driving mission
* Build a foundation for future control, planning, SLAM, and Vicon integration

## Students

The students working on this project are:

* Jimmy
* Pat

Each student will have their own folder for notes, documentation, weekly progress, and code.

## Six-Week Plan

| Week   | Main Topic                     | Goals                                                                                               | Expected Outcome                                                                               |
| ------ | ------------------------------ | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Week 1 | GitHub and ROS2 Introduction   | Learn how to use GitHub, understand the repository structure, and review basic ROS2 concepts.       | Students can access the repository, update their own folders, and understand the project goal. |
| Week 2 | Robot Setup and Basic Commands | Set up the robot, connect to the Raspberry Pi, test the robot, and learn basic ROS2 commands.       | Students can connect to the robot and list/check ROS2 topics.                                  |
| Week 3 | Sensor Data and Python Nodes   | Read basic sensor data such as LiDAR, camera, or odometry, and write simple Python ROS2 nodes.      | Students can run a simple ROS2 Python program and read sensor information.                     |
| Week 4 | Basic Motion and Safety        | Test basic driving commands, understand robot motion, and create a simple safety behavior.          | The robot can move safely and stop when needed.                                                |
| Week 5 | Simple Autonomous Mission      | Implement a simple mission such as obstacle avoidance, path following, or basic autonomous driving. | The robot can complete one simple autonomous task.                                             |
| Week 6 | Demo and Documentation         | Prepare a final demo, clean up code, and complete documentation.                                    | Students present what they built, what worked, what failed, and possible future improvements.  |

## Repository Structure

```text
ros-niim-intern/
  README.md
  docs/
  tasks/
  students/
    jimmy/
    pat/
  ros2_ws/
    src/
```

## Student Responsibilities

Each student should:

* Keep weekly notes in their own folder
* Upload useful documentation
* Save code they write or modify
* Write down problems and solutions
* Commit changes regularly
* Ask questions when something does not work

## Basic Git Workflow

```bash
git pull
git status
git add .
git commit -m "Update weekly notes"
git push
```

## Long-Term Direction

After the six-week internship, this project can be expanded toward:

* More advanced control algorithms
* Path planning and motion planning
* SLAM and map-based navigation
* Vicon-based state estimation
* LiDAR and camera sensor fusion
* Safety-critical control algorithms
* Research-level autonomous driving experiments
