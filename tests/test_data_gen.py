
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from matcher.data_gen import generate_dataset


def test_reproducibility():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_counts():
    dataset = generate_dataset(seed=42)

    assert len(dataset["candidates"]) == 300
    assert len(dataset["jobs"]) == 60
    assert len(dataset["applications"]) == 1200


def test_application_shortlisted_values():
    dataset = generate_dataset(seed=42)

    for application in dataset["applications"]:
        assert application["shortlisted"] in [0, 1]

def test_saved_files_are_byte_identical(tmp_path):
    from matcher.data_gen import save_dataset

    dataset = generate_dataset(seed=42)

    folder1 = tmp_path / "run1"
    folder2 = tmp_path / "run2"

    save_dataset(dataset, folder1)
    save_dataset(dataset, folder2)

    for name in dataset:
        file1 = (folder1 / f"{name}.jsonl").read_bytes()
        file2 = (folder2 / f"{name}.jsonl").read_bytes()

        assert file1 == file2