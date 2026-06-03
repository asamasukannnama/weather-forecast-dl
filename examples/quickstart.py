"""Quick start for weather-forecast-dl."""
from weather_forecast_dl import Pipeline, Config

def main():
    config = Config(batch_size=16, mixed_precision=True)
    pipeline = Pipeline(config=config)
    results = pipeline.run("sample_input")
    print(f"Status: {results['status']}, Time: {results['elapsed_seconds']:.3f}s")

if __name__ == "__main__":
    main()
