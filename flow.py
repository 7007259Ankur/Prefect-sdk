from prefect import flow

@flow
def my_flow():
    print("Hello from Prefect 🚀")


if __name__ == "__main__":
    my_flow.serve(
        name="test-deployment"
    )