from etl.common.logger import get_logger


def main():
    logger = get_logger("taxi-etl")
    logger.info("pipeline_started")

    # ETL steps will be added here
    # extract()

    # validate()

    # transform()

    # load()

    logger.info("pipeline_completed")

if __name__ == "__main__":
    main()