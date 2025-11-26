# Evaluation-poc

## 1. Docker with CUDA support and gazebo simulation

```bash
cd docker/gazebo-evaluator
docker build -t ros2-jazzy-gz-gpu-sim .
docker run --rm --gpus all -e TIMEOUT="15s" ros2-jazzy-gz-gpu-sim
```

