from matcher.data_gen import generate_dataset, write_dataset


def test_dataset_counts():
    data = generate_dataset(42)

    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["outcomes"]) == 1200


def test_reproducibility():
    assert generate_dataset(42) == generate_dataset(42)


def test_file_reproducibility(tmp_path):
    first = tmp_path / "first"
    second = tmp_path / "second"

    write_dataset(first, 42)
    write_dataset(second, 42)

    for name in ["candidates", "jobs", "outcomes"]:
        filename = f"{name}.jsonl"
        assert (first / filename).read_bytes() == (
            second / filename
        ).read_bytes()


def test_referential_integrity():
    data = generate_dataset(42)

    candidates = {
        c["candidate_id"] for c in data["candidates"]
    }

    jobs = {
        j["job_id"] for j in data["jobs"]
    }

    for outcome in data["outcomes"]:
        assert outcome["candidate_id"] in candidates
        assert outcome["job_id"] in jobs
        assert outcome["shortlisted"] in [0, 1]


def test_application_timestamps():
    data = generate_dataset(42)

    jobs = {
        j["job_id"]: j["created_at"]
        for j in data["jobs"]
    }

    for outcome in data["outcomes"]:
        assert outcome["applied_at"] >= jobs[outcome["job_id"]]