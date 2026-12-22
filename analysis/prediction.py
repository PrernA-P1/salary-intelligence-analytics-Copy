"""Optional illustrative model. Holdout scores apply only to synthetic data."""
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from threadpoolctl import threadpool_limits

CATEGORICAL = ['company', 'job_title', 'industry', 'city', 'education']
FEATURES = CATEGORICAL + ['experience_years', 'year']

def train(df):
    x_train, x_test, y_train, y_test = train_test_split(df[FEATURES], df.base_salary,
                                                       test_size=.2, random_state=42)
    prep = ColumnTransformer([('categories', OneHotEncoder(handle_unknown='ignore', sparse_output=False),
                               CATEGORICAL)], remainder='passthrough')
    model = make_pipeline(prep, HistGradientBoostingRegressor(max_iter=100, random_state=42))
    with threadpool_limits(limits=2):
        model.fit(x_train, y_train)
        predicted = model.predict(x_test)
    return model, {'mae': mean_absolute_error(y_test, predicted), 'r2': r2_score(y_test, predicted)}, y_test, predicted
