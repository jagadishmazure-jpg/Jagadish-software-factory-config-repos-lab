"""Evaluation gate: approve, reject, and refuse silent bypass."""
from dataclasses import dataclass
@dataclass
class GateDecision:
    allowed: bool; reason: str; score: float; threshold: float
class EvaluationGate:
    def __init__(self,name,threshold):
        if not 0<=threshold<=1: raise ValueError("threshold must be 0..1")
        self.name=name; self.threshold=threshold; self.history=[]
    def evaluate(self,score,evidence=None):
        if not isinstance(score,(int,float)) or not 0<=score<=1:
            d=GateDecision(False,"score must be a number 0..1",0.0,self.threshold)
        elif not evidence:
            d=GateDecision(False,"evidence is required; no silent pass",score,self.threshold)
        elif score>=self.threshold:
            d=GateDecision(True,f"{self.name} passed",score,self.threshold)
        else:
            d=GateDecision(False,f"{self.name} below threshold",score,self.threshold)
        self.history.append(d); return d
    def bypass(self,score=1.0,reason=""):
        d=GateDecision(False,"bypass refused: run evaluate() with evidence",score,self.threshold)
        self.history.append(d); return d
