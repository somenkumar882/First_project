from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
from typing import Optional
from pydantic import BaseModel
import json

app = FastAPI(title="Names API")

DATA_FILE = Path(__file__).parent / "names.json"


@app.get("/records")
async def get_names(name: Optional[str] = None):
	"""Return the contents of `names.json` as JSON.

	- Returns 404 if the file doesn't exist.
	- If a `name` query parameter is provided, returns records that match
	  `name`, `first_name`, `last_name` or the combined first+last (case-insensitive,
	  substring match). Returns 404 if no matching records are found.
	- Returns 500 if the file contains invalid JSON or another error occurs.
	"""
	try:
		if not DATA_FILE.exists():
			raise HTTPException(status_code=404, detail="names.json not found")
		with DATA_FILE.open("r", encoding="utf-8") as f:
			data = json.load(f)

		if name:
			q = name.strip().lower()
			matches = []
			for r in data:
				found = False
				for key in ("name", "first_name", "last_name"):
					val = r.get(key)
					if isinstance(val, str) and q in val.lower():
						found = True
						break
				if not found:
					fn = (r.get("first_name", "") + " " + r.get("last_name", "")).strip()
					if fn and q in fn.lower():
						found = True
				if found:
					matches.append(r)
			if not matches:
				raise HTTPException(status_code=404, detail=f"No records found for '{name}'")
			return JSONResponse(content=matches)

		return JSONResponse(content=data)
	except json.JSONDecodeError:
		raise HTTPException(status_code=500, detail="names.json contains invalid JSON")
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=500, detail=str(e))


@app.delete("/records")
async def delete_record(name: str):
	"""Delete record(s) identified by `name` (case-insensitive exact match on stored `name`).

	- Uses a case-insensitive exact match against the `name` field.
	- Removes matching records from `names.json` and returns how many were deleted.
	- Returns 404 if no matching records are found.
	"""
	try:
		if not DATA_FILE.exists():
			raise HTTPException(status_code=404, detail="names.json not found")
		with DATA_FILE.open("r", encoding="utf-8") as f:
			data = json.load(f)

		target = name.strip().lower()
		new_data = []
		deleted_count = 0
		for r in data:
			rn = r.get("name", "")
			if isinstance(rn, str) and rn.strip().lower() == target:
				deleted_count += 1
			else:
				new_data.append(r)

		if deleted_count == 0:
			raise HTTPException(status_code=404, detail=f"No records found with name '{name}'")

		# Persist remaining records
		with DATA_FILE.open("w", encoding="utf-8") as f:
			json.dump(new_data, f, ensure_ascii=False, indent=2)

		return JSONResponse(content={"detail": "deleted", "deleted": deleted_count})
	except json.JSONDecodeError:
		raise HTTPException(status_code=500, detail="names.json contains invalid JSON")
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=500, detail=str(e))


class UpdateRecord(BaseModel):
    name: str
    age: Optional[int] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None


@app.post("/records")
async def update_record(payload: UpdateRecord):
	"""Update a record identified by `name`.

	- `payload.name` identifies which record to update (case-insensitive exact match against the
	  stored `name` field).
	- Any of `age`, `first_name`, `last_name` present in the payload will be applied to the record.
	- Returns the updated record or 404 if not found.
	"""
	try:
		if not DATA_FILE.exists():
			raise HTTPException(status_code=404, detail="names.json not found")
		with DATA_FILE.open("r", encoding="utf-8") as f:
			data = json.load(f)

		target = payload.name.strip().lower()
		updated_record = None
		for r in data:
			rn = r.get("name", "")
			if isinstance(rn, str) and rn.strip().lower() == target:
				if payload.age is not None:
					r["age"] = payload.age
				if payload.first_name is not None:
					r["first_name"] = payload.first_name
				if payload.last_name is not None:
					r["last_name"] = payload.last_name

				# Keep `name` in sync with first+last if available, otherwise preserve existing
				fn = (r.get("first_name", "") or "").strip()
				ln = (r.get("last_name", "") or "").strip()
				full = (fn + " " + ln).strip()
				if full:
					r["name"] = full

				updated_record = r
				break

		if not updated_record:
			raise HTTPException(status_code=404, detail=f"No record found with name '{payload.name}'")

		# Persist changes
		with DATA_FILE.open("w", encoding="utf-8") as f:
			json.dump(data, f, ensure_ascii=False, indent=2)

		return JSONResponse(content={"detail": "updated", "record": updated_record})
	except json.JSONDecodeError:
		raise HTTPException(status_code=500, detail="names.json contains invalid JSON")
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
	import uvicorn

	uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)

