import pytest
from factory_config.gates import EvaluationGate
def test_pass(): assert EvaluationGate("q",0.8).evaluate(0.9,"tests").allowed
def test_reject(): assert not EvaluationGate("q",0.8).evaluate(0.4,"tests").allowed
def test_bypass(): assert not EvaluationGate("q",0.8).bypass().allowed
def test_no_evidence(): assert not EvaluationGate("q",0.8).evaluate(0.99).allowed
def test_bad_threshold():
    with pytest.raises(ValueError): EvaluationGate("q",9)
