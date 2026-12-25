"""Research the five fictional companies and print the results."""

import argparse

from leadgen.pipeline import make_planner, run_research
from leadgen.schemas import Brief


def main() -> None:
    """Run the demo without saving or approving anything."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--service", default="structural engineering")
    parser.add_argument("--country", default="United Kingdom")
    parser.add_argument("--planner", choices=["rules", "ollama"], default="rules")
    args = parser.parse_args()

    brief = Brief(service=args.service, country=args.country)
    print(f"Fictional demo data. Looking for {brief.service} with an office in {brief.country}.\n")
    for lead in run_research(brief, make_planner(args.planner)):
        print(f"{lead.company.id}  {lead.status:<22} {lead.reason}")
        for finding in lead.findings:
            print(f'       {finding.field}: "{finding.quote}" [{finding.source_id}]')


if __name__ == "__main__":
    main()
