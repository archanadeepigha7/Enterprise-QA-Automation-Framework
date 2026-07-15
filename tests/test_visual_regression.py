import os
import pytest
from src.pages.base_page import BasePage
from src.utils.visual_comparator import compare_images
from src.utils.logger import logger

@pytest.mark.visual
def test_visual_regression_example(page):
    """
    Automated visual regression test case that captures a screenshot,
    defines it as baseline if missing, and verifies visual matching.
    """
    logger.info("Initializing visual regression check")
    
    baseline_dir = "baselines"
    diff_dir = "reports/diffs"
    candidate_dir = "reports/screenshots"
    
    # Ensure folders exist
    os.makedirs(baseline_dir, exist_ok=True)
    os.makedirs(diff_dir, exist_ok=True)
    os.makedirs(candidate_dir, exist_ok=True)
    
    baseline_path = os.path.join(baseline_dir, "static_page.png")
    candidate_path = os.path.join(candidate_dir, "static_page_candidate.png")
    diff_path = os.path.join(diff_dir, "static_page_diff.png")

    # Navigate to local static HTML page
    static_file_path = os.path.abspath("tests/static_page.html")
    file_url = f"file:///{static_file_path.replace(os.sep, '/')}"
    
    base_page = BasePage(page)
    base_page.navigate(file_url)
    base_page.wait_for_load_state("load")

    # Set custom window size for consistent screenshots
    page.set_viewport_size({"width": 1280, "height": 800})

    # If baseline does not exist yet (first run), save baseline
    if not os.path.exists(baseline_path):
        logger.info(f"Baseline not found. Creating a baseline at {baseline_path}")
        page.screenshot(path=baseline_path)

    # Capture current screenshot
    page.screenshot(path=candidate_path)
    logger.info(f"Captured current screenshot to {candidate_path}")

    # Perform the pixel comparison with a 0% threshold (exact match expected)
    match = compare_images(
        baseline_path=baseline_path,
        candidate_path=candidate_path,
        diff_path=diff_path,
        threshold=0.0
    )

    assert match, "Visual mismatch detected! Check the diff report at reports/diffs/static_page_diff.png"
    logger.info("Visual regression test passed")
