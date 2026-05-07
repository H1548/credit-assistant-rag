class ConfidenceCheck():
    def checkCondfidence(self, output):
        if output['confidence'] == 'low':
            output['needs_human_review'] = True
        return output