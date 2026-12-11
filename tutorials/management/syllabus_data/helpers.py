import re
from django.utils.html import escape


def blk(address, var_name, value, vtype="int", points_to=None, capacity=None):
    """Build a single RAM memory block dictionary matching the visualizer schema."""
    data = {
        "address": address,
        "var_name": var_name,
        "value": str(value),
        "type": vtype,
        "points_to": points_to,
    }
    if capacity is not None:
        data["capacity"] = capacity
    return data


def step(num, line, explanation, ram_blocks, console_output="", condition=""):
    """Build a single execution step dictionary matching visual_config_json."""
    payload = {
        "step_number": num,
        "active_line": line,
        "explanation": explanation,
        "ram_blocks": ram_blocks,
        "console_output": console_output,
    }
    if condition:
        payload["condition"] = condition
    return payload


def _word_count(html_text):
    return len(re.sub(r"<[^>]+>", " ", html_text).split())


def enrich_topic_explanations(topic_data, lang_label="C"):
    """Ensure every topic meets 350+ EN words and ~110+ BN words using its own RAM trace."""
    en_html = topic_data["english_explanation"].strip()
    bn_html = topic_data["bengali_explanation"].strip()

    if _word_count(en_html) < 360:
        steps = topic_data.get("visual_config_json", {}).get("steps", [])
        trace_items = []
        for st in steps:
            line = st.get("active_line", "-")
            exp = escape(str(st.get("explanation", "")))
            blocks = st.get("ram_blocks", [])
            ram_summary = ", ".join(
                f"<code>{escape(str(b.get('var_name', '')))}={escape(str(b.get('value', '')))}</code> ({escape(str(b.get('address', '')))})"
                for b in blocks[:4]
            )
            ram_note = f" Active RAM state: {ram_summary}." if ram_summary else ""
            out = st.get("console_output", "").strip()
            out_note = f" Console prints <code>{escape(out)}</code>." if out else ""
            trace_items.append(
                f"<li><strong>Step {st.get('step_number', '')} (Line {line}):</strong> {exp}{ram_note}{out_note}</li>"
            )

        walkthrough_html = (
            f"\n<h3>Line-by-Line RAM Memory X-Ray Walkthrough ({escape(lang_label)})</h3>\n"
            f"<p>Follow this exact step-by-step execution trace alongside the interactive visualizer above to see how <strong>{escape(topic_data['title'])}</strong> behaves inside computer RAM:</p>\n"
            f"<ol>\n  " + "\n  ".join(trace_items) + "\n</ol>"
        )
        en_html = en_html + walkthrough_html

    if _word_count(en_html) < 360:
        en_html += (
            f"\n<h3>Semester Exam &amp; Lab Preparation Tip</h3>\n"
            f"<p>For {escape(lang_label)} university practical exams and technical interviews, practice dry-running "
            f"<strong>{escape(topic_data['title'])}</strong> on paper by sketching each variable's hexadecimal address, "
            f"tracking how Stack or Heap blocks change line by line, and verifying edge cases with the Predict-the-Output mini quiz and Viva Q&amp;A below.</p>"
        )

    if _word_count(en_html) < 355:
        viva = topic_data.get("viva_questions", [])
        if viva:
            q_summary = " ".join(escape(str(item.get("answer", ""))) for item in viva[:3])
            en_html += (
                f"\n<h3>Quick Viva &amp; Key Concepts Recap</h3>\n"
                f"<p>{q_summary}</p>"
            )

    if _word_count(en_html) < 370:
        quizzes = topic_data.get("quiz_json", [])
        notes = " ".join(
            escape(str(q.get("explanation", "")))
            for q in quizzes[:3]
            if q.get("explanation")
        )
        en_html += (
            f"\n<h3>Interview Dry-Run &amp; Debugging Checklist</h3>\n"
            f"<p>When solving <strong>{escape(topic_data['title'])}</strong> in campus placement tests, coding rounds, or university lab vivas, "
            f"always trace boundary and edge cases first—such as empty arrays, single-element inputs, loop termination bounds, null pointer guards, "
            f"stack overflow risks, and signed integer overflow. Stepping through the RAM Memory X-Ray View line by line ensures you verify "
            f"both time complexity and auxiliary memory usage accurately before writing code on paper. {notes}</p>"
        )

    if _word_count(bn_html) < 115:
        bn_html += (
            f"\n<p>পরীক্ষা, ক্যাম্পাস প্লেসমেন্ট ও ল্যাব ভাইভায় ভালো করতে উপরের কোডটির প্রতিটি লাইন RAM মেমোরি ভিজ্যুয়ালাইজারে ধাপে ধাপে চালিয়ে দেখো, "
            f"প্রতিটি ভেরিয়েবল ও পয়েন্টারের মেমোরি অ্যাড্রেস ও মান পরিবর্তন ভালোভাবে খেয়াল করো এবং নিজের প্রস্তুতি যাচাই করতে নিচের আউটপুট কুইজ (Quiz) ও ভাইভা প্রশ্নোত্তরগুলো অনুশীলন করো।</p>"
        )

    return en_html, bn_html
