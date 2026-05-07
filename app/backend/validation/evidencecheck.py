class EvidenceCheck():
    def checkEvidence(self, output):
        if not output['evidence']:
            output['needs_human_review'] = True
        if len(output['key_risks']) != len(output['evidence']):
            output['validation_warnings'].append("some evidence for the key risks are missing.")

        for i in output['evidence']:
            for k in i: 
                if not k: 
                    output['validation_warnings'].append("evidence incomplete.")


        return output
