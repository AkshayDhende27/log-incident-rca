# AI Log & Incident Root-Cause Analyzer

A lightweight, SRE-focused web application built with **Streamlit** and **OpenRouter** (via the OpenAI Python SDK) that analyzes Kubernetes, Terraform, cloud, and application error logs to identify root causes, suggest exact fixes/CLI commands, and classify incident severity.

---

## Features

- **Senior SRE Persona:** Instructs the LLM to return a structured breakdown containing:
  1. **Likely Root Cause**
  2. **Exact Fix / Command**
  3. **Severity** (`Low` / `Medium` / `High`)
- **Multi-Model Support via OpenRouter:** Switch between free and frontier models directly from the sidebar without changing code:
  - `openrouter/free` *(automatic free-tier routing)*
  - `openai/gpt-4o-mini`
  - `anthropic/claude-3.5-sonnet`
  - `google/gemini-2.5-flash`
- **Bring Your Own Key (BYOK):** API keys are entered securely as masked password inputs in the Streamlit sidebar and are never stored in code.
- **Simple, Clean UI:** Paste raw error logs, stack traces, or `kubectl describe` outputs and get instant, Markdown-formatted root-cause analysis.

---

## Tech Stack

- **Frontend / Web UI:** [Streamlit](https://streamlit.io/)
- **LLM Client:** [OpenAI Python SDK](https://github.com/openai/openai-python) configured against OpenRouter (`https://openrouter.ai/api/v1`)
- **Model Gateway:** [OpenRouter](https://openrouter.ai/)

---

## Prerequisites

- **Python 3.9+** installed on your machine
- An **OpenRouter API Key** — sign up for free at [openrouter.ai](https://openrouter.ai/) and create a key under **Keys**

---

## Installation & Local Setup

### 1. Clone the repository
```bash
git clone [https://github.com/AkshayDhende27/log-incident-rca.git](https://github.com/AkshayDhende27/log-incident-rca.git)
cd log-incident-rca
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> **Note:** If PowerShell blocks script execution, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and retry. Using a local `.venv` also avoids Windows long-path issues with packages like `streamlit.proto`.

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install --upgrade pip
pip install streamlit openai
```

---

## Usage

1. Start the Streamlit server:
   ```bash
   streamlit run app.py
   ```
   *(If `streamlit` is not recognized in your terminal, run `python -m streamlit run app.py`.)*

2. Open the local URL shown in your terminal (usually `http://localhost:8501`).

3. In the **sidebar**:
   - Paste your **OpenRouter API Key**.
   - Select a **Model** (choose `openrouter/free` to test with no billing required).

4. Paste an error log into the **Error Log** text area and click **Analyze Log**.

---

## Sample Logs to Test

### Kubernetes `CrashLoopBackOff` / `OOMKilled`
```text
2026-12-19T10:15:42Z WARN  kubelet [pod/payment-service-7d9f8b6c4-x2k9p] Back-off restarting failed container
2026-12-19T10:15:42Z ERROR kubelet [pod/payment-service-7d9f8b6c4-x2k9p] Container payment-api terminated
Reason: OOMKilled
Exit Code: 137
Limits: cpu: 500m, memory: 256Mi
Requests: cpu: 250m, memory: 128Mi
```

### Terraform EKS Node Group IAM Error
```text
Error: creating Amazon EKS Node Group (prod-eks:app-workers-v2): InvalidParameterException: Role arn:aws:iam::123456789012:role/eks-nodegroup-role is missing required trust relationship or managed policies (AmazonEKSWorkerNodePolicy, AmazonEKS_CNI_Policy, AmazonEC2ContainerRegistryReadOnly)

  with module.eks_cluster.aws_eks_node_group.workers,
  on .terraform/modules/eks_cluster/nodegroup.tf line 44
```

### AWS ECS / ECR Pull Failure
```text
2026-12-19T10:22:08Z ERROR ecs-agent [task/arn:aws:ecs:ap-south-1:123456789012:task/prod-cluster/8f9e2a1b]
CannotPullContainerError: Error response from daemon: pull access denied for [123456789012.dkr.ecr.ap-south-1.amazonaws.com/orders-api:v2.4.1](https://123456789012.dkr.ecr.ap-south-1.amazonaws.com/orders-api:v2.4.1)
denied: User: arn:aws:sts::123456789012:assumed-role/ecsTaskExecutionRole/8f9e2a1b is not authorized to perform: ecr:
