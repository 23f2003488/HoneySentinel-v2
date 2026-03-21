from core.agent_base import BaseAgent


class ContextAgent(BaseAgent):

    def think(self):
        validated = self.memory.get("validated_vulnerabilities") or []
        return f"Analyzing context and impact of {len(validated)} validated vulnerabilities"

    def act(self):
        return "Evaluating real-world impact", None

    def observe(self, result):
        validated = self.memory.get("validated_vulnerabilities") or []

        # 🔥 Simple context assumption (can later ask user)
        context = {
            "exposure": "unknown",   # can be: public / internal
            "auth": "unknown"
        }

        self.memory.update("context", context)

        final_assessment = []

        for vuln in validated:
            severity = vuln["severity"]

            # 🔥 simple upgrade logic
            if context["exposure"] == "public":
                severity = "critical"
            elif context["exposure"] == "internal":
                severity = "high"

            final_assessment.append({
                **vuln,
                "final_severity": severity,
                "impact": "Potential full system compromise if exploited"
            })

        self.memory.update("final_assessment", final_assessment)

        # 🔥 LLM explanation layer
        if final_assessment:
            prompt = f"""
            Given the vulnerabilities:

            {final_assessment}

            Explain business impact, risk level, and recommended priority.
            """

            explanation = self.llm(prompt)

            self.log("llm_context_reasoning", explanation)
            self.memory.update("context_analysis", explanation)

    def evaluate(self):
        return True