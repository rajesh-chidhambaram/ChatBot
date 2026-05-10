"""Mock interview module that serves questions, evaluates answers, and
generates feedback using simple heuristics.
"""
import json
import os
from feedback.analysis import analyze_answer
from chatbot.nlp import preprocess, jaccard_similarity


class MockInterview:
    def __init__(self, data_folder='data'):
        self.data_folder = data_folder
        qpath = os.path.join(data_folder, 'interview_questions.json')
        with open(qpath, encoding='utf-8') as f:
            self.questions = json.load(f)

    def start(self):
        """Start a mock interview; return first question state."""
        # Start with HR question then alternate types
        state = {'index': 0, 'sequence': self._build_sequence(), 'stage': 'in-progress'}
        q = state['sequence'][0]
        return {'question': q['text'], 'state': state}

    def _build_sequence(self):
        # Simple deterministic ordering: HR -> Technical -> Project -> repeat
        seq = []
        categories = ['hr', 'technical', 'project']
        for cat in categories:
            for q in self.questions.get(cat, [])[:5]:
                seq.append({'type': cat, 'text': q['question'], 'keywords': q.get('keywords', [])})
        return seq

    def handle_answer(self, state, answer):
        """Analyze an answer and return feedback + next state.

        `state` is expected to be a dict stored in session.
        """
        # analyze
        current = state['sequence'][state['index']]
        analysis = analyze_answer(answer, current)

        # prepare reply: include feedback and score
        try:
            reply = (
                f"Feedback: Confidence {analysis.get('confidence_score', 0)}/10, "
                f"Communication {analysis.get('communication_score', 0)}/10. "
                f"Notes: {analysis.get('notes', 'Good effort!')}"
            )
        except Exception as e:
            raise Exception(f"Error building reply. Analysis keys: {list(analysis.keys())}. Error: {str(e)}")

        # advance index
        next_index = state['index'] + 1
        if next_index >= len(state['sequence']):
            # finished
            next_state = None
            reply += "\nMock interview finished. You can start again anytime."
        else:
            next_state = {'index': next_index, 'sequence': state['sequence'], 'stage': 'in-progress'}
            next_q = state['sequence'][next_index]
            reply += '\nNext question: ' + next_q['text']

        return {'reply': reply, 'analysis': analysis, 'next_state': next_state}
