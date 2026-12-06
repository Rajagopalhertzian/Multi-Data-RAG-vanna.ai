import pytest
from backend.services.sql_service import SQLService
@pytest.mark.parametrize("query",["SELECT * FROM customers","WITH q AS (SELECT 1) SELECT * FROM q"])
def test_select_allowed(query): SQLService.validate_sql(query)
@pytest.mark.parametrize("query",["DROP TABLE customers","DELETE FROM customers","SELECT 1; SELECT 2","UPDATE customers SET city='x'"])
def test_mutation_rejected(query):
    with pytest.raises(ValueError): SQLService.validate_sql(query)
