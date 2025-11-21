#!/usr/bin/env python3
"""
Unified CLI Entry Point for TikTok AI Agents

Usage:
    python run.py analyze <username> [--limit N]
    python run.py research <topic>
    python run.py script <topic> [--persona NAME] [--research]
"""
import argparse
import sys
import asyncio
from agents.channel_analyzer import analyze_channel
from agents.researcher import research_topic
from agents.script_writer import write_script

def main():
    parser = argparse.ArgumentParser(
        description='TikTok AI Agents CLI',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze a TikTok channel
  python run.py analyze fireship_dev --limit 10
  
  # Research a topic
  python run.py research "RAG in AI"
  
  # Write a script
  python run.py script "RAG in AI" --persona fireship_dev
  
  # Write a script with research
  python run.py script "RAG in AI" --research
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Analyze command
    analyze_parser = subparsers.add_parser(
        'analyze',
        help='Analyze a TikTok channel and generate a persona'
    )
    analyze_parser.add_argument('username', help='TikTok username')
    analyze_parser.add_argument(
        '--limit',
        type=int,
        default=10,
        help='Number of videos to analyze (default: 10)'
    )
    
    # Research command
    research_parser = subparsers.add_parser(
        'research',
        help='Research a topic'
    )
    research_parser.add_argument('topic', help='Topic to research')
    research_parser.add_argument(
        '--max-articles',
        type=int,
        default=5,
        help='Maximum articles to find (default: 5)'
    )
    
    # Script command
    script_parser = subparsers.add_parser(
        'script',
        help='Write a TikTok script'
    )
    script_parser.add_argument('topic', help='Script topic')
    script_parser.add_argument(
        '--persona',
        help='Persona name to match style (e.g., fireship_dev)'
    )
    script_parser.add_argument(
        '--research',
        action='store_true',
        help='Research the topic before writing the script'
    )
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == 'analyze':
            print(f"\n{'='*60}")
            print(f"ANALYZING CHANNEL: {args.username}")
            print(f"{'='*60}\n")
            
            persona = analyze_channel(args.username, limit=args.limit)
            
            print(f"\n{'='*60}")
            print("ANALYSIS COMPLETE")
            print(f"{'='*60}")
            print(f"\nPersona saved to: personas/{args.username}.json")
            
        elif args.command == 'research':
            print(f"\n{'='*60}")
            print(f"RESEARCHING: {args.topic}")
            print(f"{'='*60}\n")
            
            summary = research_topic(args.topic, max_articles=args.max_articles)
            
            print(f"\n{'='*60}")
            print("RESEARCH SUMMARY")
            print(f"{'='*60}\n")
            print(summary)
            
        elif args.command == 'script':
            print(f"\n{'='*60}")
            print(f"WRITING SCRIPT: {args.topic}")
            print(f"{'='*60}\n")
            
            research_summary = None
            if args.research:
                print("Researching topic first...\n")
                research_summary = research_topic(args.topic)
                print("\nResearch complete. Writing script...\n")
            
            script = write_script(
                args.topic,
                research_summary=research_summary,
                persona=args.persona
            )
            
            print(f"\n{'='*60}")
            print("SCRIPT")
            print(f"{'='*60}\n")
            print(script)
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
