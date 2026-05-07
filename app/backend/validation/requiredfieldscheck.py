class RequiredFieldsCheck(): 
    def __init__(self):
        self.requiredList = ['answer', 'evidence', 'confidence','needs_human_review']
    def checkRequiredFields(self, output): 
        for k in self.requiredList:
            if k != 'needs_human_review' and not output[k]:
                output['validation_warnings'].append(f"missing required field {k}")
                output['needs_human_review'] = True
            elif k not in output:
                 output['validation_warnings'].append(f"missing required field {k}")
                 output['needs_human_review'] = True


        return output
    