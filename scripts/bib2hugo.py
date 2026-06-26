from core.pipeline import Pipeline

if __name__ == "__main__":

    pipeline = Pipeline()

    publications = pipeline.load()
    publications = pipeline.enrich(publications)
    pipeline.gen(publications)

    '''pipeline.validate()
    pipeline.generate()
    pipeline.finish()'''