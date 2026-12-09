# happywan-ai-free-desktop

Desktop shot planner and **ComfyUI / API** client for **HappyWan** (Alibaba Wan 3.0 & HappyHorse 1.1 unified video pipeline)—supporting continuous **45-second** clips, **50+** character/style image, video, and audio references, and synchronized native audio synthesis.

<p align="center">
<img width="1202" height="676" alt="images1" src="https://github.com/user-attachments/assets/618974c4-4ad4-4119-90de-d154d51fcaf2" />
<img width="806" height="452" alt="images2" src="https://github.com/user-attachments/assets/0a555cec-7212-4300-9a56-aa140bb93d06" />

  <img width="561" height="356" alt="image" src="https://github.com/user-attachments/assets/02e3294a-1aef-4fd9-9419-862f976b423b" />


## Multi-Shot & Reference Pipeline

- **2–6 Shot Sequence Stitcher (`happywan_cli/shot_planner.py`)** — builds JSON timelines for continuous multi-shot renders up to 3 minutes.
- **Reference Consistency:** Binds character sheets, first/last keyframes, and ambient audio clips into a single API payload (`configs/wan3_happyhorse.yaml`).
<img width="1080" height="608" alt="image" src="https://github.com/user-attachments/assets/9f4857ce-497e-426c-b3bc-7cecfe4a8d88" />

<img width="1206" height="678" alt="images3" src="https://github.com/user-attachments/assets/19c8cf18-54e0-4495-8f2d-9f0dbf5a0fbb" />
<img width="802" height="450" alt="images4" src="https://github.com/user-attachments/assets/45569b6e-4583-4cd1-a516-3fe53806e55e" />

```bash
python -m happywan_cli.shot_planner --engine happyhorse-1.1 --shots 4 --duration 45
```

<p align="center">
  
<img width="606" height="606" alt="images5" src="https://github.com/user-attachments/assets/c0c19706-11f8-491d-8d02-34507798d547" />
