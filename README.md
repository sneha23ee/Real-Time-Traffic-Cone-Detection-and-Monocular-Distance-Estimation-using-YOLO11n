**Name:** R Sneha   
**GitHub:** sneha23ee  
**Email:** sneha23ravi@gmail.com  
**Phone:** 8078358052


# Traffic Cone Detection and Distance Estimation

## Project Overview
A computer vision project using YOLO11n to detect traffic cones and estimate approximate distance from a monocular camera image.

## Features
- Traffic cone detection using YOLO11n.
- Approximate monocular distance estimation.
- PyTorch model and ONNX export.
- CPU inference benchmarking.

## Dataset
The dataset contains one detection class:
- Cone (class ID 0)

The dataset is divided into training, validation and testing subsets.

## Model Training
- Architecture: YOLO11n
- Image size: 320 x 320
- Training epochs: 15
- Device: CPU

## Distance Estimation
Distance is estimated using the pinhole camera model.

The calculation uses assumed camera parameters and an assumed cone height of 0.5 metres. Calibration with the actual camera and cone is required for reliable real-world measurements.

## Model Files
- models/best.pt: trained PyTorch model
- models/best.onnx: exported ONNX model

## Benchmark Results
Device: CPU
Average inference time: 37.04 ms
Approximate FPS: 27.0

These results are from the PyTorch CPU benchmark.

## Running the Project

Activate the environment:

    source venv/bin/activate

Run detection on test images:

    yolo predict model=models/best.pt source=dataset/images/test imgsz=320

Run the ONNX model:

    yolo predict model=models/best.onnx source=dataset/images/test imgsz=320

Run the benchmark:

    python src/benchmark.py

Run webcam detection:

    python src/detect.py --source 0

Press q to close the webcam window.

## Limitations
- Currently trained for traffic cone detection only.
- Distance estimates are approximate and depend on assumed camera parameters.
- Benchmark results are from CPU inference.

## Future Improvements
- Camera calibration for more accurate distance estimation.
- Add more obstacle classes.
- Test on real-world robotics camera footage.
- Optimize inference for edge devices.

## Detection Results

### PyTorch Model (YOLO11n)
![PyTorch Detection](screenshots/pytorch_detection.png)

### ONNX Model
![ONNX Detection](screenshots/onnx_detection.png)

## Performance Evaluation

The trained YOLO11n model was evaluated on a CPU using the test dataset.

| Parameter | Result |
|---|---|
| Model | YOLO11n |
| Execution device | CPU |
| Input resolution | 320 × 320 |
| Benchmark iterations | 30 |
| Average inference time | 37.04 ms |
| Approximate inference speed | 27 FPS |

The benchmark measures PyTorch model inference on the CPU. The reported FPS is an approximate average calculated from the measured inference time. It does not represent complete camera-to-robot system latency.

## Distance Estimation

The project uses monocular distance estimation based on the pinhole camera model:

**Distance = (Focal Length × Actual Object Height) / Pixel Height**

The current implementation uses:
- Assumed traffic cone height: 0.5 metres.
- Assumed horizontal camera field of view: 70 degrees.
- Image reference width: 640 pixels.

These parameters are assumptions rather than experimentally calibrated camera measurements. Therefore, the estimated distance is approximate and should not be treated as ground-truth measurement.

## Limitations

- The current model is trained to detect traffic cones only.
- Detection performance depends on lighting, image quality, object visibility and dataset diversity.
- Distance estimation requires actual camera calibration for improved accuracy.
- The reported 27 FPS is a CPU benchmark, not an embedded-device or GPU performance result.
- ONNX export was completed, but its inference speed has not been independently benchmarked.

## Future Scope

- Add additional obstacle categories such as barriers and stop signs.
- Perform camera calibration for more reliable distance estimation.
- Evaluate ONNX Runtime performance.
- Deploy and test the model on an embedded robotics platform.
- Integrate detection and distance estimation with a ROS 2 navigation pipeline.
