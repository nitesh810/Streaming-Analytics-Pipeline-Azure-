CREATE EXTERNAL DATA SOURCE gold_streaming_storage
WITH (
    LOCATION = 'https://ststreamingpd.dfs.core.windows.net/gold',
    CREDENTIAL = adls_streaming_credential
);
