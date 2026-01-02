# Text Thingy V2

A Markov Chain text predictor.

## Usage

1.  **Train the model**:
    ```bash
    python3 cli.py train <path_to_text_file>
    ```

2.  **Chat/Predict**:
    ```bash
    python3 cli.py chat
    ```

## Example
```bash
# Create a sample file
echo "hello world hello python" > sample.txt

# Train
python3 cli.py train sample.txt

# Chat
python3 cli.py chat
> hello
hello world hello python
```
