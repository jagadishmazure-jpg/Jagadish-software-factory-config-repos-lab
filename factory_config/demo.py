from .parser import parse_config, parse_markdown_sections
from .registry import RepositoryRegistry
from .gates import EvaluationGate
CONFIG="""
name: northharvest-factory
version: "1.0"
environment: dev
repositories:
  - name: northharvest-orders
    permissions: [read, write_branch, open_pr]
  - name: northharvest-docs
    permissions: [read, comment]
gates:
  quality_threshold: 0.8
  require_human_review: true
"""
GUIDE="""
## Purpose
Build small, reviewed changes.
## Rules
Never merge without human review.
"""
def main():
    cfg=parse_config(CONFIG)
    print("factory:",cfg["name"],"env",cfg["environment"])
    print("repositories:",[r["name"] for r in cfg["repositories"]])
    print("quality threshold:",cfg["gates"]["quality_threshold"])
    reg=RepositoryRegistry()
    for r in cfg["repositories"]: reg.connect(r["name"],r["permissions"],cfg["environment"])
    print("orders can open_pr:",reg.can("northharvest-orders","open_pr"))
    print("docs can write_branch:",reg.can("northharvest-docs","write_branch"))
    print("guide sections:",list(parse_markdown_sections(GUIDE)))
    gate=EvaluationGate("quality",cfg["gates"]["quality_threshold"])
    print("gate pass:",gate.evaluate(0.9,evidence="tests").allowed)
    print("gate reject:",gate.evaluate(0.4,evidence="tests").allowed)
    print("gate bypass refused:",not gate.bypass().allowed)
if __name__=="__main__": main()
