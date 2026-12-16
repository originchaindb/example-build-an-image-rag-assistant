# Build an image RAG assistant

**Auction catalogues** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3507) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#build-an-image-rag-assistant)

**Which shelf holds the lamp in this picture?** Image retrieval augmented generation lets an assistant answer using a record linked to a picture. Looking at a lamp alone cannot tell you the shelf in a warehouse.

CLIP turns a drawing of a lamp into a list of numbers. OriginChainDB compares that list with the pictures in the catalogue. The closest match gives a small language model a caption to read before it answers.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-build-an-image-rag-assistant.git
cd example-build-an-image-rag-assistant
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | finish | caption |
| --- | --- | --- |
| Arc | Brass | Brass lamp on shelf seven |
| Beam | Silver | Silver lamp on shelf two |
| Stem | Copper | Copper lamp on shelf four |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.lamps` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, finish
FROM unishop.lamps
ORDER BY id;
```

Inspect the catalogue. Arc is the brass lamp. Use its drawing as the reference and check the code the search returns.

### 2. Answer the question

```sql
SELECT id, caption
FROM unishop.lamps
WHERE id = 'Arc';
```

Read the caption for Arc. It says shelf seven. The Python project passes the retrieved caption to the model and shows the source next to the draft.

```json
[
  {
    "id": "Arc",
    "caption": "Brass lamp on shelf seven"
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

Try `python explore.py Beam`. CLIP retrieves an image key. SQL fetches that row’s caption. FLAN-T5 generates a draft from the caption. Compare the last word with the shelf in the draft. This example is caption-based image RAG. It cannot infer an unrecorded shelf from pixels.

![Arc](images/Arc.png) ![Beam](images/Beam.png) ![Stem](images/Stem.png)

The sample images are original synthetic drawings. The script encodes the three bundled pictures and writes a vector per picture to the practice table. Use only a disposable development database.

Install local inference with `python -m pip install -r model-requirements.txt`. On first use, the project downloads pinned public ONNX weights from Hugging Face. Computation runs locally on the CPU without a model API key. The sample database receives the records and, for image search, the derived vectors. Treat generated language as a draft and compare it to the original source. See the [CLIP model](https://huggingface.co/Xenova/clip-vit-base-patch32) and [FLAN-T5 model](https://huggingface.co/Xenova/flan-t5-small) for model details.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

Try a different lamp. If the caption never mentions a shelf, the assistant should say it cannot tell.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
