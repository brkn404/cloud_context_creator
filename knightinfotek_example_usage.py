#!/usr/bin/env python3
"""
KnightInfotek Enhanced Context Builder - Example Usage
=====================================================

This example demonstrates how to use the enhanced context builder
for various research scenarios and LLM integrations.

Author: KnightInfotek
"""

from knightinfotek_enhanced_context_builder import KnightInfotekEnhancedContextBuilder
import json

def basic_research_example():
    """Basic research example"""
    print("🔍 Basic Research Example")
    print("=" * 50)
    
    # Initialize the builder
    builder = KnightInfotekEnhancedContextBuilder()
    
    # Research a cybersecurity topic
    research = builder.research_topic("zero-day vulnerability management")
    
    # Display results
    print(f"\n✅ Research Complete!")
    print(f"Topic: {research.topic}")
    print(f"Type: {research.topic_type}")
    print(f"Context Length: {len(research.context)} characters")
    print(f"Enhanced Prompt: {len(research.enhanced_prompt)} characters")
    print(f"Technical Depth: {research.technical_depth}")
    
    return research

def ai_ml_research_example():
    """AI/ML research example"""
    print("\n🤖 AI/ML Research Example")
    print("=" * 50)
    
    builder = KnightInfotekEnhancedContextBuilder()
    
    # Research an AI/ML topic
    research = builder.research_topic("adversarial machine learning attacks")
    
    print(f"\n✅ AI/ML Research Complete!")
    print(f"Topic: {research.topic}")
    print(f"Type: {research.topic_type}")
    print(f"Technical Depth: {research.technical_depth}")
    
    return research

def technical_architecture_example():
    """Technical architecture research example"""
    print("\n⚙️ Technical Architecture Example")
    print("=" * 50)
    
    builder = KnightInfotekEnhancedContextBuilder()
    
    # Research a technical topic
    research = builder.research_topic("microservices security architecture")
    
    print(f"\n✅ Technical Research Complete!")
    print(f"Topic: {research.topic}")
    print(f"Type: {research.topic_type}")
    print(f"Technical Depth: {research.technical_depth}")
    
    return research

def export_research_results(research_list):
    """Export research results to a summary file"""
    print("\n💾 Exporting Research Summary")
    print("=" * 50)
    
    summary = {
        "total_research": len(research_list),
        "research_topics": [],
        "topic_type_distribution": {},
        "technical_depth_count": 0,
        "average_context_length": 0,
        "average_prompt_length": 0
    }
    
    total_context = 0
    total_prompt = 0
    
    for research in research_list:
        # Add topic info
        summary["research_topics"].append({
            "topic": research.topic,
            "topic_type": research.topic_type,
            "timestamp": research.timestamp,
            "context_length": len(research.context),
            "prompt_length": len(research.enhanced_prompt),
            "technical_depth": research.technical_depth
        })
        
        # Count topic types
        topic_type = research.topic_type
        summary["topic_type_distribution"][topic_type] = summary["topic_type_distribution"].get(topic_type, 0) + 1
        
        # Count technical depth
        if research.technical_depth:
            summary["technical_depth_count"] += 1
        
        # Accumulate lengths
        total_context += len(research.context)
        total_prompt += len(research.enhanced_prompt)
    
    # Calculate averages
    summary["average_context_length"] = total_context / len(research_list)
    summary["average_prompt_length"] = total_prompt / len(research_list)
    
    # Save summary
    with open("knightinfotek_research_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    
    print(f"📊 Research Summary:")
    print(f"   Total Research Topics: {summary['total_research']}")
    print(f"   Topic Type Distribution: {summary['topic_type_distribution']}")
    print(f"   Technical Depth Topics: {summary['technical_depth_count']}")
    print(f"   Average Context Length: {summary['average_context_length']:.0f} characters")
    print(f"   Average Prompt Length: {summary['average_prompt_length']:.0f} characters")
    print(f"   Summary saved to: knightinfotek_research_summary.json")

def main():
    """Main example function"""
    print("🚀 KnightInfotek Enhanced Context Builder - Examples")
    print("=" * 60)
    print("Demonstrating various research scenarios and capabilities")
    print()
    
    # Run examples
    research_list = []
    
    try:
        # Basic cybersecurity research
        research1 = basic_research_example()
        research_list.append(research1)
        
        # AI/ML research
        research2 = ai_ml_research_example()
        research_list.append(research2)
        
        # Technical architecture research
        research3 = technical_architecture_example()
        research_list.append(research3)
        
        # Export summary
        export_research_results(research_list)
        
        print(f"\n🎉 All examples completed successfully!")
        print(f"Check the 'knightinfotek_research/' directory for detailed results")
        
    except Exception as e:
        print(f"❌ Error running examples: {e}")
        print("Make sure you have the required dependencies installed:")
        print("pip install -r knightinfotek_requirements.txt")

if __name__ == "__main__":
    main()
