import pytest

from fraud_scoring.features import build_features, FEATURES


def test_data_is_sorted(features_test_data):
    out = build_features(features_test_data).collect()
    assert out["step"].to_list() == [23, 24, 25]


def test_sender_history_has_no_look_ahead(features_test_data):
    out = build_features(features_test_data).collect()
    assert out["sender_prev_txns"].to_list() == [0, 1, 2]


def test_log_amount_is_calculated(features_test_data):
    out = build_features(features_test_data).collect()
    assert out["log_amount"].to_list() == [
        pytest.approx(0),
        pytest.approx(0.6931471805599453),
        pytest.approx(13.815511557963774)
    ]


def test_hour_feature_is_derived(features_test_data):
    out = build_features(features_test_data).collect()
    assert out["hour"].to_list() == [23, 0, 1]


def test_transfer_flag_is_derived(features_test_data):
    out = build_features(features_test_data).collect()
    assert out["is_transfer"].to_list() == [0, 1, 0]


def test_cash_out_flag_is_derived(features_test_data):
    out = build_features(features_test_data).collect()
    assert out["is_cash_out"].to_list() == [0, 0, 1]


def test_feature_columns(features_test_data):
    out = build_features(features_test_data).collect()
    assert out.columns == FEATURES