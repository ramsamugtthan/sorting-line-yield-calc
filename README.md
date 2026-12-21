        # sorting-line-yield-calc

        Compute mass balance, resin recovery yield, and reject rates across sorting line stages.

        Part of a plastic-recycling toolkit focused on resin identification codes (RIC #1-#7), sorting workflows, and contamination checks. Built with the Python 3.10+ standard library (zero external dependencies).

        ## Usage

        ```bash
python3 sort_yield.py --input-kg 1000 --stream PET=620 --stream HDPE=230 --stream reject=130
```

        ## Tests

        ```bash
        python3 -m unittest discover -v
        ```

        ## License

        MIT
