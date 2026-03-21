from core.agent_base import BaseAgent


class ReportAgent(BaseAgent):

    def think(self):
        return "Synthesizing final security report from all agent outputs"

    def act(self):
        return "Compiling report", None

    def observe(self, result):
        vulnerabilities = self.memory.get("vulnerabilities") or []
        validated = self.memory.get("validated_vulnerabilities") or []
        final_assessment = self.memory.get("final_assessment") or []
        context_analysis = self.memory.get("context_analysis") or ""
        exploit_analysis = self.memory.get("exploit_analysis") or ""

        # 🔥 Risk scoring logic (simple but effective)
        risk_score = 0

        for v in final_assessment:
            if v["final_severity"] == "critical":
                risk_score += 5
            elif v["final_severity"] == "high":
                risk_score += 3
            elif v["final_severity"] == "medium":
                risk_score += 2
            else:
                risk_score += 1

        if risk_score >= 8:
            risk_level = "CRITICAL"
        elif risk_score >= 5:
            risk_level = "HIGH"
        elif risk_score >= 3:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        # 🔥 LLM final synthesis
        prompt = f"""
        You are a senior security auditor.

        Vulnerabilities detected:
        {vulnerabilities}

        Validated vulnerabilities:
        {validated}

        Context analysis:
        {context_analysis}

        Exploit analysis:
        {exploit_analysis}

        Create a final structured security report with:
        1. Executive Summary
        2. Key Risks
        3. Technical Details
        4. Recommended Fixes
        """

        final_report = self.llm(prompt)

        report = {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "final_report": final_report,
            "findings": final_assessment
        }

        self.memory.update("final_report", report)

        self.log("final_report_generated", report)

    def evaluate(self):
        return True