"""
Parquet schema inspection utility.

Reads parquet metadata only.
Does not load dataset contents into memory.
"""

from pathlib import Path
import argparse
import json

import pyarrow.parquet as pq

from etl.common.logger import get_logger


logger = get_logger(__name__)



def inspect_parquet(
    file_path: Path
) -> dict:
    """
    Extract parquet metadata.

    Does not scan parquet rows.
    """


    parquet = pq.ParquetFile(
        file_path
    )


    schema = parquet.schema_arrow


    metadata = parquet.metadata


    return {

        "file": file_path.name,

        "path": str(file_path),

        "file_size_mb":
            round(
                file_path.stat().st_size
                /
                (1024 * 1024),
                2
            ),


        "rows":
            metadata.num_rows,


        "row_groups":
            metadata.num_row_groups,


        "created_by":
            metadata.created_by,


        "columns": [

            {

                "name":
                    field.name,


                "type":
                    str(field.type),


                "nullable":
                    field.nullable

            }

            for field in schema

        ]

    }



def find_parquet_files(
    directory: Path
):

    return sorted(
        directory.glob(
            "*.parquet"
        )
    )



def main():

    parser = argparse.ArgumentParser(

        description=
        "Inspect parquet file schemas"

    )


    parser.add_argument(

        "--path",

        required=True,

        help=
        "Parquet file or directory"

    )


    parser.add_argument(

        "--output",

        default=None,

        help=
        "Optional JSON output file"

    )


    args = parser.parse_args()


    path = Path(
        args.path
    )


    if path.is_file():

        files = [path]


    elif path.is_dir():

        files = find_parquet_files(
            path
        )


    else:

        raise FileNotFoundError(
            path
        )



    results = []


    for file in files:

        logger.info(

            "inspecting_parquet",

            file=file.name

        )


        results.append(

            inspect_parquet(file)

        )



    print(

        json.dumps(

            results,

            indent=4

        )

    )



    if args.output:

        output = Path(
            args.output
        )


        output.write_text(

            json.dumps(

                results,

                indent=4

            )

        )


        logger.info(

            "schema_exported",

            output=str(output)

        )



if __name__ == "__main__":

    main()