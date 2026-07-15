import os
from PIL import Image, ImageChops, ImageDraw
from src.utils.logger import logger

def compare_images(baseline_path: str, candidate_path: str, diff_path: str = None, threshold: float = 0.0) -> bool:
    """
    Compares two images pixel-by-pixel.
    
    :param baseline_path: Path to the golden baseline image.
    :param candidate_path: Path to the current test run screenshot.
    :param diff_path: Path to write the diff image highlighting differences.
    :param threshold: Allowed ratio of differing pixels (0.0 to 1.0). e.g., 0.02 allows 2% difference.
    :return: True if the images match within threshold, False otherwise.
    """
    logger.info(f"Comparing baseline {baseline_path} with candidate {candidate_path}")
    
    if not os.path.exists(baseline_path):
        logger.error(f"Baseline image not found: {baseline_path}")
        return False
        
    if not os.path.exists(candidate_path):
        logger.error(f"Candidate image not found: {candidate_path}")
        return False

    with Image.open(baseline_path) as img1, Image.open(candidate_path) as img2:
        # Convert to same mode if different
        if img1.mode != img2.mode:
            logger.warning(f"Image modes differ ({img1.mode} vs {img2.mode}). Converting both to RGB.")
            img1 = img1.convert("RGB")
            img2 = img2.convert("RGB")
            
        # Check size dimensions
        if img1.size != img2.size:
            logger.warning(f"Image dimensions differ: Baseline {img1.size} vs Candidate {img2.size}")
            # Resize candidate to fit baseline for comparison
            img2 = img2.resize(img1.size)

        # Calculate pixel difference
        diff = ImageChops.difference(img1, img2)
        
        # Calculate bounding box of differences
        bbox = diff.getbbox()
        if bbox is None:
            logger.info("Images are identical.")
            return True

        # Calculate percentage of differing pixels
        # Get data of non-zero pixels
        pixels = diff.getdata()
        diff_pixels = sum(1 for p in pixels if (isinstance(p, int) and p > 0) or (isinstance(p, tuple) and sum(p) > 0))
        total_pixels = img1.size[0] * img1.size[1]
        diff_ratio = diff_pixels / total_pixels
        
        logger.info(f"Visual diff pixel ratio: {diff_ratio:.6f} (Threshold allowed: {threshold:.6f})")

        if diff_ratio > threshold:
            logger.warning(f"Visual regression detected! Difference ratio {diff_ratio:.6f} > threshold {threshold:.6f}")
            if diff_path:
                # Ensure the path exists
                diff_dir = os.path.dirname(diff_path)
                if diff_dir and not os.path.exists(diff_dir):
                    os.makedirs(diff_dir)
                
                # Create a visual red overlay highlight for diffs
                background = img1.convert("RGBA")
                overlay = Image.new("RGBA", img1.size, (255, 0, 0, 0))
                draw = ImageDraw.Draw(overlay)
                
                # Check pixel differences and color red in overlay
                # For performance, use ImageChops and mask the diff
                mask = diff.convert("L").point(lambda x: 255 if x > 0 else 0)
                red_image = Image.new("RGBA", img1.size, (255, 0, 0, 120)) # semi-transparent red
                highlighted = Image.composite(red_image, background, mask)
                highlighted.save(diff_path)
                logger.info(f"Visual diff saved to {diff_path}")
            return False
            
        logger.info("Images match within allowed threshold.")
        return True
