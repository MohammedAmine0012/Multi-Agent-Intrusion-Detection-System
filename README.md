# Multi-Agent Intrusion Detection System

A distributed intrusion detection system that monitors network traffic across multiple protocols (HTTP, SSH, FTP) using machine learning for attack detection.

## Features

- **Multi-protocol Support**: Monitors HTTP, SSH, and FTP traffic
- **Real-time Detection**: Uses Scapy for live packet capture and analysis
- **Machine Learning**: Random Forest models trained on CICIDS2017 dataset
- **Web Interface**: Centralized dashboard for monitoring alerts
- **Modular Architecture**: Easy to extend with new protocol agents

## Prerequisites

- Python 3.7+
- pip (Python package manager)
- Network interface with promiscuous mode privileges

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/multi-agent-ids.git
   cd multi-agent-ids
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Download the CICIDS2017 dataset and place the CSV files in the project root:
   - `HTTP_CICIDS2017.csv`
   - `SSH_CICIDS2017.csv`
   - `FTP_CICIDS2017.csv`

## Usage

### Training the Models

To train new models using the CICIDS2017 dataset:

```bash
python train_models_cicids2017.py
```

### Running the System

1. Start the orchestrator (in one terminal):
   ```bash
   python flask_orchestrator.py
   ```

2. Start the agents (in separate terminals):
   ```bash
   python agent_http_live.py
   python agent_ssh_live.py
   python agent_ftp_live.py
   ```

3. Access the web interface at: [http://localhost:5000](http://localhost:5000)

## Project Structure

```
.
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── flask_orchestrator.py       # Central alert management server
├── train_models_cicids2017.py  # Model training script
├── preprocess_cicids2017.py    # Data preprocessing
├── explore_cicids2017.py       # Data exploration
├── agent_http_live.py         # HTTP traffic monitoring agent
├── agent_ssh_live.py          # SSH traffic monitoring agent
├── agent_ftp_live.py          # FTP traffic monitoring agent
├── model_HTTP.joblib          # Pre-trained HTTP model
├── model_SSH.joblib           # Pre-trained SSH model
└── model_FTP.joblib           # Pre-trained FTP model
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- CICIDS2017 Dataset for network traffic data
- Scapy for packet manipulation
- Scikit-learn for machine learning
