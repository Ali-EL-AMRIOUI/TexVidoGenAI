# TexVidoGenAI

AI-powered text-to-video generation application using Wan2.1 model with GPU acceleration.

## Features

- Text to video generation using Wan2.1 1.3B model
- GPU acceleration with CUDA support
- Async job queue for handling multiple requests
- REST API with FastAPI
- Web interface for testing
- Automatic GPU memory management

## Prerequisites

- Python 3.10 or higher
- NVIDIA GPU with at least 16GB VRAM
- NVIDIA drivers 525+ and CUDA 12.4+
- 30GB free disk space for model weights

## Installation

### 1. Clone the repository

git clone https://github.com/Ali-EL-AMRIOUI/TexVidoGenAI.git
cd TexVidoGenAI

### 2. Create virtual environment

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

### 3. Install dependencies

cd backend
pip install -r requirements.txt

### 4. Download model weights

The model will be downloaded automatically on first run. This may take 10-20 minutes and requires 25GB disk space.

## Usage

### Start the backend server

cd backend
uvicorn app.main:app --reload

Server runs at http://localhost:8000

### Open the web interface

Open frontend/index.html in your browser

### API endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /generate | Submit video generation request |
| GET | /status/{job_id} | Check generation status |
| GET | /docs | FastAPI interactive documentation |

### Example API request

curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a cat running on grass", "duration": 3}'

### Example response

{
  "job_id": "abc123",
  "status": "processing"
}

### Check job status

curl http://localhost:8000/status/abc123

## Project structure

TexVidoGenAI/
├── .dockerignore
├── .gitignore
├── README.md
├── docker-compose.yml
├── backend/
│   ├── .env
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── main.py
│       ├── api/
│       │   ├── routes_generate.py
│       │   ├── routes_status.py
│       │   └── routes_user.py
│       ├── config/
│       │   └── env.py
│       ├── core/
│       │   ├── config.py
│       │   └── settings.py
│       ├── gpu/
│       │   └── local_gpu.py
│       ├── models/
│       │   ├── request_models.py
│       │   └── response_models.py
│       ├── scheduler/
│       │   ├── job_queue.py
│       │   ├── job_store.py
│       │   └── worker.py
│       ├── services/
│       │   ├── assembler_service.py
│       │   ├── audio_service.py
│       │   ├── prompt_service.py
│       │   ├── sync_service.py
│       │   └── video_service.py
│       ├── static/
│       │   ├── assets/
│       │   │   └── music/
│       │   │       └── epic_battle.mp3
│       │   ├── tmp/
│       │   └── videos/
│       ├── storage/
│       │   └── local_storage.py
│       └── utils/
│           ├── file_manager.py
│           ├── helpers.py
│           └── logger.py
└── frontend/
    └── index.html

## Configuration

### Environment variables

| Variable | Description | Default |
|----------|-------------|---------|
| CUDA_VISIBLE_DEVICES | GPU device ID | 0 |

### Generation parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| prompt | Text description of the video | Required |
| duration | Video duration in seconds | 3 |
| provider | GPU provider (local/colab/drive) | local |

## Performance

- Generation time: 30-60 seconds for 3-second video at 720p
- VRAM usage: 16 GB with optimizations
- Output resolution: 640x384 (adjustable)
- Output format: MP4 at 8fps

## Troubleshooting

### Out of Memory error

Reduce resolution in local_gpu.py:

height=320,
width=512,

### Slow generation

The first generation is slower as models load into memory. Subsequent generations are faster.

### No video generated

Check the backend/app/static/videos/ directory. Ensure the directory exists and is writable.

## Docker support

### Build and run with Docker

docker build -t texvidogenai-backend ./backend
docker run -d -p 8000:8000 --gpus all texvidogenai-backend

### Docker Compose

docker-compose up --build

## License

MIT License - see LICENSE file for details

## Author

Ali EL AMRIOUI

## Acknowledgments

- Wan2.1 model by Wan-AI
- Hugging Face Diffusers library
- FastAPI framework