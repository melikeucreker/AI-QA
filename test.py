from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric
answer_relevancy_metric = AnswerRelevancyMetric()
test_case=LLMTestCase(
    input="who is the current president of the united states?",
    expected_output="Joe Biden is the current president of the United States.",
    retrieval_context=["Joe Biden is the 46th and current president of the United States, having taken office on January 20, 2021."],
)
answer_relevancy_metric.measure(test_case)
print(answer_relevancy_metric.score)

