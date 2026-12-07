import sys
from analyzer.report import build_report

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_data/app.log"
    print(build_report(path))
