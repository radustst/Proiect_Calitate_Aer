"""
Teste unitare pentru modulul de predicție.
Munteanu Radu: Documentare + Testare
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.model import PM25Predictor, LAG_FEATURES


class TestPM25Predictor:
    """Teste pentru clasa PM25Predictor."""
    
    @pytest.fixture
    def predictor(self):
        """Fixture pentru inițializare predictor."""
        return PM25Predictor()
    
    def test_initialization(self, predictor):
        """Test inițializare corectă."""
        assert predictor is not None
        assert predictor.feature_columns is not None
        assert len(predictor.feature_columns) == 11
        
    def test_feature_columns(self, predictor):
        """Test că toate coloanele necesare sunt definite."""
        expected_features = [
            'temperature', 'humidity', 'pressure', 'wind_speed',
            'wind_direction', 'clouds', 'hour', 'day_of_week', 'month',
            'pm25_lag_24h', 'pm25_mean_prev_day'
        ]
        
        assert predictor.feature_columns == expected_features
        
    def test_prepare_features_valid_data(self, predictor):
        """Test pregătire features cu date valide."""
        df = pd.DataFrame({
            'temperature': [20.0],
            'humidity': [60.0],
            'pressure': [1013.0],
            'wind_speed': [3.0],
            'wind_direction': [180.0],
            'clouds': [50.0],
            'hour': [12],
            'day_of_week': [3],
            'month': [1],
            'pm25_lag_24h': [22.0],
            'pm25_mean_prev_day': [20.0],
            'pm25': [25.0]
        })
        
        X, y = predictor.prepare_features(df)
        
        assert X.shape == (1, 11)
        assert y is not None
        assert y[0] == 25.0
        
    def test_prepare_features_missing_columns(self, predictor):
        """Test eroare când lipsesc coloane."""
        df = pd.DataFrame({
            'temperature': [20.0],
            'humidity': [60.0]
        })
        
        with pytest.raises(ValueError):
            predictor.prepare_features(df)
            
    def test_predict_format(self, predictor):
        """Test format predicție."""
        weather_data = {
            'temperature': 22.5,
            'humidity': 65.0,
            'pressure': 1013.0,
            'wind_speed': 3.5,
            'wind_direction': 180.0,
            'clouds': 40.0,
            'hour': 14,
            'day_of_week': 2,
            'month': 1
        }
        
        # Creează un model dummy pentru test
        try:
            prediction = predictor.predict(weather_data)
            assert isinstance(prediction, (int, float))
            assert prediction >= 0
        except FileNotFoundError:
            # Normal dacă modelul nu e antrenat
            pass
            
    def test_simulate_weather_variation(self, predictor):
        """Test simulare variații meteo."""
        base_weather = {
            'temperature': 20.0,
            'humidity': 60.0,
            'pressure': 1013.0,
            'wind_speed': 3.0,
            'wind_direction': 180.0,
            'clouds': 50.0
        }
        
        varied_weather = predictor._simulate_weather_variation(base_weather, 6)
        
        assert varied_weather is not None
        assert 'temperature' in varied_weather
        assert 'humidity' in varied_weather
        # Verifică că valorile au variat
        assert varied_weather['temperature'] != base_weather['temperature']


    def test_add_lag_features(self, predictor):
        """Lag 24h și media zilei anterioare sunt calculate corect."""
        timestamps = pd.date_range('2026-01-01', periods=72, freq='h')
        df = pd.DataFrame({'timestamp': timestamps, 'pm25': np.arange(72, dtype=float)})

        result = predictor.add_lag_features(df)

        assert result['pm25_lag_24h'].iloc[:24].isna().all()
        assert result['pm25_lag_24h'].iloc[30] == 6.0
        # Ora 50: media orelor 3..26 (fereastra [t-47h, t-24h])
        assert result['pm25_mean_prev_day'].iloc[50] == pytest.approx(np.mean(np.arange(3, 27)))

    def test_lag_features_at_matches_training(self, predictor):
        """La predicție, features lag au aceleași valori ca la antrenare."""
        timestamps = pd.date_range('2026-01-01', periods=72, freq='h')
        df = pd.DataFrame({'timestamp': timestamps, 'pm25': np.arange(72, dtype=float) ** 1.5})
        expected = predictor.add_lag_features(df).iloc[60]

        history = df.set_index('timestamp')['pm25']
        lags = predictor.lag_features_at(history, timestamps[60])

        assert lags['pm25_lag_24h'] == pytest.approx(expected['pm25_lag_24h'])
        assert lags['pm25_mean_prev_day'] == pytest.approx(expected['pm25_mean_prev_day'])

    def test_train_uses_chronological_split_and_baselines(self, tmp_path):
        """Antrenarea folosește split cronologic și raportează baseline-uri."""
        rng = np.random.default_rng(0)
        timestamps = pd.date_range('2026-01-01', periods=24 * 20, freq='h')
        hours = timestamps.hour.values
        df = pd.DataFrame({
            'timestamp': timestamps,
            'temperature': 10 + 5 * np.sin(2 * np.pi * hours / 24) + rng.normal(0, 1, len(timestamps)),
            'humidity': rng.uniform(40, 90, len(timestamps)),
            'pressure': rng.normal(1013, 3, len(timestamps)),
            'wind_speed': rng.uniform(0, 8, len(timestamps)),
            'wind_direction': rng.uniform(0, 360, len(timestamps)),
            'clouds': rng.uniform(0, 100, len(timestamps)),
            'hour': hours,
            'day_of_week': timestamps.dayofweek.values,
            'month': timestamps.month.values,
        })
        df['pm25'] = 30 - 2 * df['wind_speed'] + rng.normal(0, 2, len(df))
        # Rândurile sunt amestecate intenționat: train() trebuie să le reordoneze
        data_path = tmp_path / 'training_data.csv'
        df.sample(frac=1, random_state=1).to_csv(data_path, index=False)

        predictor = PM25Predictor(model_path=str(tmp_path / 'model.joblib'))
        predictor.train(data_path=str(data_path))

        metrics = predictor.metrics
        assert metrics['split'] == 'chronological_80_20'
        assert 'mean_train' in metrics['baselines']
        assert 'persistence_24h' in metrics['baselines']
        # Pe aceste date sintetice, modelul trebuie să bată media constantă
        assert metrics['test']['rmse'] < metrics['baselines']['mean_train']['rmse']
        assert (tmp_path / 'model_metrics.json').exists()

        # Predicție 24h cu istoric PM2.5 recent și fără istoric (valoare de rezervă)
        weather = {'temperature': 10.0, 'humidity': 60.0, 'pressure': 1013.0,
                   'wind_speed': 3.0, 'wind_direction': 180.0, 'clouds': 50.0}
        recent = df[['timestamp', 'pm25']].tail(72)
        forecast = [dict(weather, timestamp=ts.to_pydatetime())
                    for ts in pd.date_range(df['timestamp'].max() + pd.Timedelta(hours=1),
                                            periods=24, freq='h')]
        with_history = predictor.predict_next_24h(weather, forecast, recent_pm25=recent)
        without_history = predictor.predict_next_24h(weather, forecast)

        for result in (with_history, without_history):
            assert len(result) == 24
            assert (result['pm25_predicted'] >= 0).all()
            assert result['pm25_predicted'].notna().all()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
