# Quickstart: In-Memory Python Todo Console Application

This guide provides the steps to set up and run the application locally.

## Prerequisites

-   Python 3.13+
-   `uv` package manager (`pip install uv`)

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment**:
    ```bash
    uv venv
    ```

3.  **Activate the virtual environment**:
    -   On Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

4.  **Install dependencies** (if any are added in the future):
    ```bash
    uv pip install -r requirements.txt
    ```

## Running the Application

Once the setup is complete, you can run the application from the root of the project directory:

```bash
python -m src.main
```

This will start the interactive console menu where you can manage your to-do list.
