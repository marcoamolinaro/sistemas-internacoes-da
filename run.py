from app.app import create_dash_app

if __name__ == "__main__":
    app = create_dash_app()
    # Host 0.0.0.0 facilita rodar em containers/VMs
    app.run(host="0.0.0.0", port=8050, debug=True)
