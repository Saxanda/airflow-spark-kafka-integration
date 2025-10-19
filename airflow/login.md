15b4dd4cc74c8812e66c32c50282941f08431efd0ef8c065c870fa97fc900d75

  airflow-scheduler:
    environment:
      - AIRFLOW__API_AUTH__JWT_SECRET=15b4dd4cc74c8812e66c32c50282941f08431efd0ef8c065c870fa97fc900d75

  airflow-webserver:
    environment:
      - AIRFLOW__API_AUTH__JWT_SECRET=15b4dd4cc74c8812e66c32c50282941f08431efd0ef8c065c870fa97fc900d75

  airflow-worker:
    environment:
      - AIRFLOW__API_AUTH__JWT_SECRET=15b4dd4cc74c8812e66c32c50282941f08431efd0ef8c065c870fa97fc900d75

  airflow-triggerer:
    environment:
      - AIRFLOW__API_AUTH__JWT_SECRET=15b4dd4cc74c8812e66c32c50282941f08431efd0ef8c065c870fa97fc900d75

  airflow-apiserver:
    environment:
      - AIRFLOW__API_AUTH__JWT_SECRET=15b4dd4cc74c8812e66c32c50282941f08431efd0ef8c065c870fa97fc900d75