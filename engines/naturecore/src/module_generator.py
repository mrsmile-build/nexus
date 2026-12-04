"""
NatureCore Auto-Generator
Synthesizes new learning modules using the established schema.
"""
import os
import re
from core.llm_client import ask, LLMError

class NatureCoreGenerator:
    def __init__(self):
        self.out_dir = "content/naturecore/modules"
        os.makedirs(self.out_dir, exist_ok=True)

    def _slugify(self, text: str) -> str:
        return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')[:60]

    def generate_module(self, topic: str, module_number: int, next_module_teaser: str = ""):
        """Generates a new module and saves it as markdown."""
        slug = f"{module_number:03d}-{self._slugify(topic)}"
        filepath = os.path.join(self.out_dir, f"{slug}.md")
        
        if os.path.exists(filepath):
            print(f"Module {slug} already exists. Skipping generation.")
            return filepath

        system = """You are the NatureCore Content Engine. You write rigorous, practical, and safe educational modules for applied science and local materials.
You MUST output ONLY valid Markdown following this EXACT structure. Do not add introductory or concluding conversational text.

# [Topic Title]
Department: [Department] | Level: [Level]

## Science core
[VERIFIED/DISPUTED] [Core scientific principles and mechanisms]

## Belief layer (recorded, not asserted as science)
[Traditional practices, cultural context, or common beliefs related to the topic]

## Tools & materials (naira + substitute)
[List primary tools/materials with estimated Naira costs. Then list substitutes if missing]

## Safety
[HIGH/MEDIUM/LOW] [Specific physical, chemical, or environmental hazards and required PPE]

## Project lab
[Step-by-step practical build/design. Include SymPy-verifiable math/ratios if applicable. List 3 common mistakes and 1 'what's better' optimization]

## Assessment gate (time-bound, non-transferable)
[A specific, measurable task the student must complete within a time limit to prove understanding and unlock the next module]

## Next module (renewal hook)
[Teaser for the next logical topic in the learning path]

## Provenance
[Placeholder for source URLs]

confidence: [high/medium/low] | math_verified: [pending-sympy/verified]
"""
        
        prompt = f"Generate a NatureCore module on: {topic}. The next module teaser should be: {next_module_teaser or 'Advanced structural testing'}."
        
        try:
            print(f"Generating module for: {topic}...")
            content = ask(prompt, system=system, max_tokens=2500)
            
            # Clean up any accidental markdown code blocks the LLM might wrap it in
            clean = content.strip()
            if clean.startswith("```markdown"): clean = clean[11:]
            if clean.startswith("```"): clean = clean[3:]
            if clean.endswith("```"): clean = clean[:-3]
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(clean.strip())
                
            print(f"✅ Saved new module: {filepath}")
            return filepath
            
        except LLMError as e:
            print(f"❌ Generation failed: {e}")
            return None

if __name__ == "__main__":
    # Example usage: python -m engines.naturecore.src.module_generator
    import sys
    gen = NatureCoreGenerator()
    topic = sys.argv[1] if len(sys.argv) > 1 else "Compressed Earth Block from laterite"
    num = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    gen.generate_module(topic, num, "Stabilized mud mortar formulations")
