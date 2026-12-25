"""validate_llmstxt in skills/geo/scripts/llmstxt_generator.py, with requests.get replaced."""

import pytest

from conftest import load_script

SITE = "https://example.com/blog/post?page=2"
LLMS_URL = "https://example.com/llms.txt"
LLMS_FULL_URL = "https://example.com/llms-full.txt"


class FakeResponse:
    def __init__(self, status_code, text=""):
        self.status_code = status_code
        self.text = text


@pytest.fixture
def validate(monkeypatch):
    """Return run(pages): validate_llmstxt(SITE) where pages maps a URL to (status, text).

    A URL that is not in pages answers 404. Every call goes to the fake, so no test opens a socket.
    """
    module = load_script("llmstxt_generator")

    def run(pages):
        calls = []

        def fake_get(url, **kwargs):
            calls.append(url)
            page = pages.get(url, (404, ""))
            if isinstance(page, Exception):
                raise page
            return FakeResponse(*page)

        monkeypatch.setattr(module.requests, "get", fake_get)
        return module.validate_llmstxt(SITE), calls

    return run


def test_valid_file(validate, fixture_text):
    text = fixture_text("llms_valid.txt")
    result, calls = validate({LLMS_URL: (200, text)})

    assert calls == [LLMS_URL, LLMS_FULL_URL]
    assert result["url"] == LLMS_URL
    assert result["exists"] is True
    assert result["format_valid"] is True
    assert result["issues"] == []
    assert result["has_title"] and result["has_description"]
    assert result["has_sections"] and result["has_links"]
    assert result["section_count"] == 2
    assert result["link_count"] == 5
    assert result["content"] == text
    assert result["full_version"] == {"url": LLMS_FULL_URL, "exists": False}


def test_file_with_no_title(validate, fixture_text):
    result, _ = validate({LLMS_URL: (200, fixture_text("llms_no_title.txt"))})

    assert result["exists"] is True
    assert result["has_title"] is False
    assert result["format_valid"] is False
    assert result["issues"] == ["Missing title (should start with '# Site Name')"]


def test_missing_file(validate, fixture_text):
    result, calls = validate({LLMS_URL: (404, fixture_text("llms_missing.txt"))})

    assert calls == [LLMS_URL, LLMS_FULL_URL]
    assert result["exists"] is False
    assert result["format_valid"] is False
    assert result["issues"] == ["llms.txt returned status 404"]
    assert result["content"] == ""
    assert result["suggestions"] == []
    assert result["full_version"]["exists"] is False


def test_fetch_error_becomes_an_issue(validate):
    result, _ = validate({LLMS_URL: ConnectionError("no route")})

    assert result["exists"] is False
    assert result["format_valid"] is False
    assert result["issues"] == ["Error fetching llms.txt: no route"]


def test_full_version_is_found(validate, fixture_text):
    text = fixture_text("llms_valid.txt")
    result, _ = validate({LLMS_URL: (200, text), LLMS_FULL_URL: (200, text)})

    assert result["full_version"] == {"url": LLMS_FULL_URL, "exists": True}
