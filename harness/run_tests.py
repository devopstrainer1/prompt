import json
import os

# This harness uses a mock model call for CI. Replace `call_model` with real API calls.

PROMPTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'prompts')
TESTS_FILE = os.path.join(PROMPTS_DIR, 'tests', 'test_finance_assistant_v1.json')
TEMPLATE_FILE = os.path.join(PROMPTS_DIR, 'templates', 'finance_assistant_v1.md')


def load_tests():
    with open(TESTS_FILE) as f:
        return json.load(f)


def load_template():
    with open(TEMPLATE_FILE) as f:
        return f.read()


def call_model(prompt):
    # Mock response for CI. Implement actual model calls here.
    return '{"answer": "This is a mocked response.", "sources": [], "confidence_score": 0.5}'


def validate_output(output_str):
    try:
        out = json.loads(output_str)
        return all(k in out for k in ["answer", "sources", "confidence_score"])
    except Exception:
        return False


def run():
    tests = load_tests()
    template = load_template()
    results = []
    for t in tests:
        prompt = template.replace('{context}', '')
        prompt = prompt.replace('{user_message}', t['input'])
        response = call_model(prompt)
        ok = validate_output(response)
        results.append({'input': t['input'], 'ok': ok, 'response': response})
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    run()
