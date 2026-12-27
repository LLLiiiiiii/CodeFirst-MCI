"""DeepSeek zero-shot direct classification using CodeFirst-MCI definitions."""

import os

from run_qwen_direct_baseline import ARCHIVE, main


if __name__ == "__main__":
    main(
        default_model="deepseek-v4-pro",
        default_base_url=os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
        default_output=ARCHIVE / "deepseek_direct_codefirst_definitions",
        settings={"temperature": 0, "max_tokens": 512, "stream": False,
                  "extra_body": {"thinking": {"type": "disabled"}}},
        key_name="DEEPSEEK_API_KEY",
    )