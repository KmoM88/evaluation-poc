FROM nvidia/cuda:13.0.0-base-ubuntu24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt update && \
    apt install -y --no-install-recommends \
    wget \
    gnupg \
    lsb-release \
    tzdata \
    locales \
    curl \
	file \
    software-properties-common \
    python3-pip \
    && apt clean
RUN locale-gen en_US en_US.UTF-8 && \
    update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8 && \
    export LANG=en_US.UTF-8
RUN apt install software-properties-common && \
	add-apt-repository universe
RUN export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F\" '{print $4}') && \
    echo "Using resolved ROS_APT_SOURCE_VERSION: ${ROS_APT_SOURCE_VERSION}" && \
    curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo ${UBUNTU_CODENAME:-${VERSION_CODENAME}})_all.deb" && \
    dpkg -i /tmp/ros2-apt-source.deb && \
    rm /tmp/ros2-apt-source.deb
RUN curl https://packages.osrfoundation.org/gazebo.gpg --output /usr/share/keyrings/pkgs-osrf-archive-keyring.gpg && \
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/pkgs-osrf-archive-keyring.gpg] https://packages.osrfoundation.org/gazebo/ubuntu-stable $(lsb_release -cs) main" | tee /etc/apt/sources.list.d/gazebo-stable.list
RUN apt update && \
    apt install -y --no-install-recommends \
    ros-jazzy-ros-base \
    ros-jazzy-ros-gz-sim \
    gz-harmonic \
    && apt autoremove -y \
    && apt clean \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY launch_simulation.py .
CMD ["/bin/bash", "-c", "nvidia-smi && source /opt/ros/jazzy/setup.bash && timeout $TIMEOUT ros2 launch /app/launch_simulation.py"]