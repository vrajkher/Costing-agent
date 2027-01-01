#!/usr/bin/env python3
"""Run the general specialist costing agent for one company (DRAFT FOR CMA REVIEW).

    python3 run.py --company kothi_steel
"""
import os, runpy, sys

sys.argv[0] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "specialist_costing_agent", "costing_agent.py")
runpy.run_path(sys.argv[0], run_name="__main__")
