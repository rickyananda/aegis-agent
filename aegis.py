#!/usr/bin/env python3
"""
AEGIS — Autonomous Engineering & General Intelligence System
Main entry point for the multi-agent orchestration framework.
"""

import argparse
import sys
import os
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from core.orchestrator import Orchestrator
from core.config import load_config
from utils.logger import setup_logger


def parse_args():
    parser = argparse.ArgumentParser(
        description="AEGIS - Multi-Agent AI Orchestration Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python aegis.py --task "Audit /project for vulnerabilities"
  python aegis.py --task "Build a web scraper for product prices" --agents 3
  python aegis.py --config custom.yaml --task "Analyze dataset.csv"
        """
    )
    
    parser.add_argument(
        "--task", "-t",
        required=True,
        help="The task description for AEGIS to complete"
    )
    
    parser.add_argument(
        "--config", "-c",
        default="config.yaml",
        help="Path to configuration file (default: config.yaml)"
    )
    
    parser.add_argument(
        "--agents", "-a",
        type=int,
        default=3,
        help="Maximum concurrent agents (default: 3)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show task decomposition without execution"
    )
    
    return parser.parse_args()


def main():
    args = parse_args()
    
    # Setup logging
    logger = setup_logger(verbose=args.verbose)
    logger.info("🛡️ AEGIS — Autonomous Engineering & General Intelligence System")
    logger.info(f"📋 Task: {args.task}")
    
    # Load configuration
    config = load_config(args.config)
    config.max_concurrent_agents = args.agents
    
    # Initialize orchestrator
    orchestrator = Orchestrator(config=config, logger=logger)
    
    if args.dry_run:
        # Show task decomposition without execution
        decomposition = orchestrator.decompose_task(args.task)
        print("\n📊 Task Decomposition:")
        print("=" * 60)
        for i, subtask in enumerate(decomposition, 1):
            print(f"{i}. [{subtask.agent_type}] {subtask.description}")
            if subtask.dependencies:
                print(f"   Dependencies: {', '.join(str(d) for d in subtask.dependencies)}")
        print("=" * 60)
        return
    
    # Execute task
    try:
        result = orchestrator.execute(args.task)
        
        print("\n" + "=" * 60)
        print("✅ TASK COMPLETED")
        print("=" * 60)
        print(f"📊 Status: {result.status}")
        print(f"⏱️  Duration: {result.duration:.2f}s")
        print(f"🤖 Agents used: {result.agents_used}")
        print(f"🔧 Tool calls: {result.tool_calls}")
        print(f"📝 Output:\n{result.output}")
        print("=" * 60)
        
    except KeyboardInterrupt:
        logger.warning("⚠️ Task interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"❌ Task failed: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
