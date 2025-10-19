# Bee Detection with Object Detection Models

Comparing multiple deep learning object detection architectures for automated bee detection in images.

## Models Implemented

- **YOLO** - Real-time single-shot detector
- **Faster R-CNN + MobileNet** - Two-stage detector
- **FCOS + MobileNet** - Anchor-free detector
- **RetinaNet + MobileNet** - Focal loss-based detector
- **SSD** - Single-shot multibox detector

## Tech Stack

Python • PyTorch/TensorFlow • OpenCV • MobileNet • YOLO

## Project Structure

- `train_*_FINAL.ipynb` - Training notebooks for each model
- `split_dataset.py` - Dataset partitioning
- `adjust_labels.py` - Label preprocessing
- `bees.yaml` - Dataset configuration

## What This Shows

- Implementation of 5 state-of-the-art object detection models
- Mobile-optimized architectures (MobileNet backbones)
- Complete ML pipeline: data prep → training → evaluation
- Model comparison and benchmarking
