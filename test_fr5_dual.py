import pybullet as p
import pybullet_data
import time
import os

# 1) 连接 PyBullet GUI
p.connect(p.GUI)

# 设置搜索路径和重力
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

# 加载地面
p.loadURDF("plane.urdf")

# 计算双臂 URDF 文件路径
base_dir = os.path.dirname(os.path.abspath(__file__))
urdf_path = os.path.join(base_dir, "fr5_model", "urdf", "fr5_dual.urdf")

print("Loading:", urdf_path)

# 加载双臂 URDF
robot = p.loadURDF(
    urdf_path,
    basePosition=[0, 0, 0],
    baseOrientation=p.getQuaternionFromEuler([0, 0, 0]),
    useFixedBase=True
)

print("Robot ID =", robot)
print("Total joints =", p.getNumJoints(robot))

# 打印前 20 个关节检查
for j in range(min(20, p.getNumJoints(robot))):
    info = p.getJointInfo(robot, j)
    print(j, info[1].decode())

# 主循环
while True:
    p.stepSimulation()
    time.sleep(1/240)
