from app import create_app

app = create_app()

if __name__ == '__main__':
    # Porta padrão 5000. Em produção, use Gunicorn/uvicorn WSGI server.
    app.run(host='127.0.0.1', port=5000, debug=True)
