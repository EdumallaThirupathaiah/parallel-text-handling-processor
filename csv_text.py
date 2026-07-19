TEXT_COLUMN_ALIASES = {
    "comment",
    "comments",
    "content",
    "full text",
    "message",
    "raw text",
    "review",
    "review text",
    "text",
    "tweet text",
}


def normalize_column_name(column):
    return str(column).strip().lower().replace("-", " ").replace("_", " ")


def extract_text_from_csv(dataframe):
    text_columns = [
        column
        for column in dataframe.columns
        if normalize_column_name(column) in TEXT_COLUMN_ALIASES
    ]

    if not text_columns:
        text_columns = list(
            dataframe.select_dtypes(include=["object", "string"]).columns
        )

    if not text_columns:
        return ""

    values = (
        dataframe[text_columns]
        .fillna("")
        .astype(str)
        .apply(
            lambda row: " ".join(
                value.strip() for value in row if value.strip()
            ),
            axis=1,
        )
    )
    return "\n".join(value for value in values if value.strip())
