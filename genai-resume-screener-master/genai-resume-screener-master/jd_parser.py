import re

def parse_jd(jd_text):
    # Basic cleanup (optional)
    jd_text = jd_text.strip()
    jd_text = re.sub(r'\s+', ' ', jd_text)
    return jd_text
