# Ansible Example — Deploy the MLOps API

Ansible playbook that deploys the API container
(`projects/end-to-end-mlops`, image from
`devops/docker/Dockerfile.api`) on the local Docker host:
creates the network, starts the container, and waits for `/health`.

## Usage

```bash
docker build -f devops/docker/Dockerfile.api -t mlops-api:latest .
cd devops/ansible
ansible-galaxy collection install -r requirements.yml
ansible-playbook -i inventory.ini playbook.yml
curl http://localhost:8000/health
```

## Configure

Override variables without editing the playbook:

```bash
ansible-playbook -i inventory.ini playbook.yml \
  -e api_port=8080 \
  -e mlflow_tracking_uri=http://localhost:5000
```

## Notes

- Idempotent: re-running converges to the same state.
- For a remote host, replace `localhost ansible_connection=local`
  in `inventory.ini` with the server address and SSH user.
