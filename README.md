# Trading Bot

This is a simple trading bot structure.

## Structure

- `bot/`: Contains the core logic.
  - `client.py`: Wrapper for the exchange client.
  - `orders.py`: Order placement logic.
  - `validators.py`: Input validation helpers.
  - `logging_config.py`: Logging configuration.
- `cli.py`: Command Line Interface entry point.

## Usage

```bash
pip install -r requirements.txt
python cli.py --action buy --pair BTCUSD
```
