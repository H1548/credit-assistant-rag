from validation.confidencecheck import ConfidenceCheck
from validation.evidencecheck import EvidenceCheck
from validation.requiredfieldscheck import RequiredFieldsCheck
from validation.schemacheck import SchemaCheck

class ValiationService():
    def __init__(self):
        self.confCheck = ConfidenceCheck()
        self.evdCheck = EvidenceCheck()
        self.reqfieldCheck = RequiredFieldsCheck()
        self.schemaCheck  = SchemaCheck()
    def validation_check(self, output, schema):
        
        output = self.schemaCheck.checkSchema(schema, output)
        output = self.reqfieldCheck.checkRequiredFields(output)
        output = self.evdCheck.checkEvidence(output)
        output = self.confCheck.checkCondfidence(output)
        return output
