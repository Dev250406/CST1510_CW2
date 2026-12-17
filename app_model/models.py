"""
models.py - Custom classes and objects for Python GitHub repositories.
"""

from pathlib import Path
import pandas as pd


class Repository:
    """Represents a single GitHub repository from the Python organisation."""

    def __init__(
        self,
        name,
        language,
        stargazers_count=0,
        forks_count=0,
        open_issues_count=0,
        size=0,
        created_at="",
    ):
        self.name = "" if pd.isna(name) else str(name)
        self.language = "Unknown" if pd.isna(language) else str(language)
        self.stargazers_count = 0 if pd.isna(stargazers_count) else int(stargazers_count)
        self.forks_count = 0 if pd.isna(forks_count) else int(forks_count)
        self.open_issues_count = 0 if pd.isna(open_issues_count) else int(open_issues_count)
        self.size = 0 if pd.isna(size) else int(size)
        self.created_at = "" if pd.isna(created_at) else str(created_at)

    def popularity_score(self):
        """Return a simple engagement score based on stars and forks."""
        return self.stargazers_count + (self.forks_count * 2)

    def is_popular(self, min_stars=1000):
        """Check whether the repository meets a minimum star threshold."""
        return self.stargazers_count >= min_stars

    def summary(self):
        """Return a short readable string describing this repository."""
        return (
            f"{self.name} ({self.language}) — "
            f"{self.stargazers_count} stars, {self.forks_count} forks"
        )

    def to_dict(self):
        """Convert this object back into a dictionary for SQLite/CSV storage."""
        return {
            "name": self.name,
            "language": self.language,
            "stargazers_count": self.stargazers_count,
            "forks_count": self.forks_count,
            "open_issues_count": self.open_issues_count,
            "size": self.size,
            "created_at": self.created_at,
        }

    def __repr__(self):
        return (
            f"Repository(name={self.name!r}, language={self.language!r}, "
            f"stars={self.stargazers_count})"
        )


class RepositoryCollection:
    """Stores and analyses a group of Repository objects."""

    def __init__(self, repositories=None):
        self.repositories = list(repositories) if repositories is not None else []

    @classmethod
    def from_dataframe(cls, df):
        """Build a RepositoryCollection object from a pandas DataFrame."""
        items = []
        for _, row in df.iterrows():
            repo = Repository(
                name=row.get("name", ""),
                language=row.get("language", ""),
                stargazers_count=row.get("stargazers_count", 0),
                forks_count=row.get("forks_count", 0),
                open_issues_count=row.get("open_issues_count", 0),
                size=row.get("size", 0),
                created_at=row.get("created_at", ""),
            )
            items.append(repo)
        return cls(items)

    def filter_by_language(self, language):
        """Return all Repository objects matching the given language."""
        target = language.strip().lower()
        return [
            repo for repo in self.repositories
            if repo.language.lower() == target
        ]

    def top_by_stars(self, limit=5):
        """Return the top repositories ordered from most to fewest stars."""
        return sorted(
            self.repositories,
            key=lambda repo: repo.stargazers_count,
            reverse=True,
        )[:limit]

    def total_stars(self):
        """Return the total number of stars across all stored repositories."""
        return sum(repo.stargazers_count for repo in self.repositories)

    def average_stars(self):
        """Return the average stars per repository (0.0 if empty)."""
        if not self.repositories:
            return 0.0
        return round(self.total_stars() / len(self.repositories), 2)

    def __len__(self):
        return len(self.repositories)


if __name__ == "__main__":
    csv_path = Path(__file__).parent.parent / "DATA" / "raw.csv"
    if csv_path.exists():
        data = pd.read_csv(csv_path)
        collection = RepositoryCollection.from_dataframe(data)
    else:
        sample = Repository("cpython", "C", 65000, 31000, 8000, 500000, "2017-02-10")
        collection = RepositoryCollection([sample])

    print(f"Loaded {len(collection)} repository objects")
    print(f"Total stars: {collection.total_stars()}")
    print(f"Average stars: {collection.average_stars()}")
    print("Top 3 by stars:")
    for repo in collection.top_by_stars(3):
        print(" -", repo.summary(), "| score:", repo.popularity_score())