class SchemaCheck():
    def checkSchema(self, schema, output):
        try:
           schema.model_validate(output)
        except Exception as e: 
            output["validation_warnings"].append(f"Schema validation failed: {str(e)}")
        return output