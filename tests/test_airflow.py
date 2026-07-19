from pathlib import Path


def test_dag_exists():

    dag = Path("dags/trade_pipeline.py")

    assert dag.exists()


def test_dag_not_empty():

    dag = Path("dags/trade_pipeline.py")

    assert dag.stat().st_size > 0