cmake_minimum_required(VERSION 3.5)
project(juhyeok_homework2_pkg)

if(NOT CMAKE_C_STANDARD)
  set(CMAKE_C_STANDARD 99)
endif()
if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# 서비스 인터페이스 생성
rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/MultiplyTwoInts.srv"
)

ament_export_dependencies(rosidl_default_runtime)

# Python 서버/클라이언트 스크립트 설치
install(PROGRAMS
  scripts/juhyeokserver.py
  scripts/juhyeokclient.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
