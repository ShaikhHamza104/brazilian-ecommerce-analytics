import importlib

import e_commerce_sales_analysis.config as config


def test_get_db_url_escapes_credentials(monkeypatch):
    monkeypatch.setattr(config, "DB_USER", "user@name")
    monkeypatch.setattr(config, "DB_PASSWORD", "p@ss:word/1")
    monkeypatch.setattr(config, "DB_HOST", "db.example.com")
    monkeypatch.setattr(config, "DB_PORT", 3306)
    monkeypatch.setattr(config, "DB_NAME", "olist")

    url = config.get_db_url()
    assert "user%40name:p%40ss%3Aword%2F1@db.example.com:3306/olist" in url


def test_db_ssl_ca_path_fallback(monkeypatch):
    monkeypatch.delenv("DB_SSL_CA", raising=False)
    monkeypatch.setenv("DB_SSL_CA_PATH", "/tmp/ca.pem")
    reloaded = importlib.reload(config)
    assert reloaded.DB_SSL_CA == "/tmp/ca.pem"
