# Test Coverage Analysis Report

**Project:** STEM Racing Aero-Optimiser (Pin)
**Date:** 2025-12-17
**Analyst:** Claude Code

---

## Executive Summary

The Ekleipsis-Sims codebase currently has **zero test coverage**. No test files, test frameworks, or coverage tools are present. This document provides a detailed analysis of the existing code and proposes a comprehensive testing strategy.

---

## Current State

| Metric | Status |
|--------|--------|
| Test Files | 0 |
| Test Frameworks Installed | None |
| Test Configuration Files | None |
| Code Coverage Tools | None |
| CI/CD Test Integration | None |

### Source Code Summary

| Module | Lines | Complexity | Priority |
|--------|-------|------------|----------|
| `app/core/geometry.py` | 61 | High | Critical |
| `app/core/optimiser.py` | 44 | Medium | Critical |
| `app/main.py` | 38 | Low | High |
| `app/tasks.py` | 22 | Medium | High |
| `app/schemas.py` | 12 | Low | Medium |

**Total Python Lines:** ~177

---

## Proposed Test Coverage Areas

### 1. Unit Tests (Highest Priority)

#### 1.1 CarGenerator Class (`app/core/geometry.py`)

**Current Issues:**
- No validation of input parameters
- No bounds checking for geometric constraints
- Exception handling is generic

**Recommended Tests:**

```python
# tests/unit/test_geometry.py

class TestCarGenerator:
    # Parameter validation tests
    def test_generate_with_default_params(self)
    def test_generate_with_custom_params(self)
    def test_generate_with_negative_length_raises_error(self)
    def test_generate_with_zero_body_radius_raises_error(self)
    def test_generate_with_extreme_wing_angle(self)

    # Output validation tests
    def test_stl_file_created_successfully(self)
    def test_stl_filename_format(self)
    def test_output_folder_created_if_missing(self)

    # Geometric constraint tests
    def test_canister_housing_fits_co2_cartridge(self)
    def test_fuselage_dimensions_within_rules(self)
    def test_wing_positioning_correct(self)
```

**Coverage Target:** 90%

#### 1.2 Optimization Logic (`app/core/optimiser.py`)

**Current Issues:**
- Physics surrogate model has no validation
- No test that optimal solutions are actually optimal
- Search space bounds are hardcoded without verification

**Recommended Tests:**

```python
# tests/unit/test_optimiser.py

class TestRunOptimizationLogic:
    # Basic functionality
    def test_optimization_returns_valid_result(self)
    def test_optimization_with_minimum_trials(self)
    def test_optimization_with_maximum_trials(self)

    # Physics model validation
    def test_drag_penalty_increases_with_angle(self)
    def test_drag_penalty_increases_with_radius(self)
    def test_downforce_bonus_increases_with_angle(self)
    def test_lap_time_formula_correctness(self)

    # Parameter bounds
    def test_length_within_valid_range(self)
    def test_body_radius_within_valid_range(self)
    def test_wing_span_within_valid_range(self)
    def test_wing_angle_within_valid_range(self)

    # Output validation
    def test_result_contains_required_fields(self)
    def test_stl_file_generated_for_best_params(self)
    def test_download_url_format_correct(self)
```

**Coverage Target:** 85%

#### 1.3 Pydantic Schemas (`app/schemas.py`)

**Current Issues:**
- Limited validation rules
- No custom validators for domain logic

**Recommended Tests:**

```python
# tests/unit/test_schemas.py

class TestOptimizationRequest:
    def test_valid_request(self)
    def test_default_n_trials(self)
    def test_n_trials_below_minimum_raises(self)
    def test_n_trials_above_maximum_raises(self)
    def test_missing_team_name_raises(self)

class TestCarResult:
    def test_valid_result(self)
    def test_all_required_fields_present(self)
```

**Coverage Target:** 100%

---

### 2. API Integration Tests (High Priority)

#### 2.1 FastAPI Endpoints (`app/main.py`)

**Recommended Tests:**

```python
# tests/integration/test_api.py

class TestAPIEndpoints:
    # Index route
    def test_index_returns_html(self)
    def test_index_content_type(self)

    # Optimization endpoint
    def test_start_optimization_returns_202(self)
    def test_start_optimization_returns_task_id(self)
    def test_start_optimization_with_invalid_trials(self)
    def test_start_optimization_missing_team_name(self)

    # Status endpoint
    def test_get_status_pending_task(self)
    def test_get_status_completed_task(self)
    def test_get_status_failed_task(self)
    def test_get_status_invalid_task_id(self)

    # Downloads
    def test_download_existing_file(self)
    def test_download_nonexistent_file_returns_404(self)
```

**Coverage Target:** 80%

---

### 3. Celery Task Tests (Medium Priority)

#### 3.1 Background Tasks (`app/tasks.py`)

**Recommended Tests:**

```python
# tests/integration/test_tasks.py

class TestOptimizeCarTask:
    def test_task_registered_in_celery(self)
    def test_task_updates_progress_state(self)
    def test_task_returns_result_on_success(self)
    def test_task_handles_optimization_failure(self)
    def test_task_generates_unique_job_id(self)
```

**Note:** These require mocking Celery or using `celery.contrib.testing`.

**Coverage Target:** 70%

---

### 4. End-to-End Tests (Lower Priority)

**Recommended Tests:**

```python
# tests/e2e/test_optimization_flow.py

class TestFullOptimizationFlow:
    def test_complete_optimization_workflow(self)
    def test_stl_file_downloadable_after_completion(self)
    def test_multiple_concurrent_optimizations(self)
```

**Note:** These require Docker Compose and real service integration.

---

## Implementation Plan

### Phase 1: Setup Test Infrastructure

1. **Add test dependencies to `requirements.txt`:**
   ```
   pytest==8.0.0
   pytest-cov==4.1.0
   pytest-asyncio==0.23.0
   httpx==0.26.0  # For FastAPI TestClient
   ```

2. **Create `pytest.ini`:**
   ```ini
   [pytest]
   testpaths = tests
   python_files = test_*.py
   python_classes = Test*
   python_functions = test_*
   asyncio_mode = auto
   addopts = --cov=app --cov-report=html --cov-report=term-missing
   ```

3. **Create test directory structure:**
   ```
   tests/
   ├── __init__.py
   ├── conftest.py
   ├── unit/
   │   ├── __init__.py
   │   ├── test_geometry.py
   │   ├── test_optimiser.py
   │   └── test_schemas.py
   └── integration/
       ├── __init__.py
       ├── test_api.py
       └── test_tasks.py
   ```

### Phase 2: Implement Unit Tests

| Priority | Module | Estimated Tests |
|----------|--------|-----------------|
| 1 | `test_schemas.py` | 8 |
| 2 | `test_geometry.py` | 12 |
| 3 | `test_optimiser.py` | 15 |

### Phase 3: Implement Integration Tests

| Priority | Module | Estimated Tests |
|----------|--------|-----------------|
| 1 | `test_api.py` | 12 |
| 2 | `test_tasks.py` | 5 |

### Phase 4: CI/CD Integration

1. Add GitHub Actions workflow for automated testing
2. Require tests to pass before merge
3. Generate coverage badges

---

## Specific Risk Areas Requiring Testing

### 1. Geometric Validity (Critical)

The `CarGenerator` creates 3D models that must:
- Fit official F1 in Schools dimension rules
- Have proper CO2 canister housing (9.5mm radius, 55mm depth)
- Have correctly positioned and angled wings

**Risk:** Invalid geometry could waste 3D printing material or violate competition rules.

### 2. Parameter Bounds (High)

The optimizer uses these bounds:
- `length`: 170.0 - 210.0 mm
- `body_radius`: 12.0 - 18.0 mm
- `wing_span`: 50.0 - 80.0 mm
- `wing_angle`: 0.0 - 25.0 degrees

**Risk:** No validation that these bounds comply with official rules.

### 3. Physics Model Accuracy (Medium)

The simplified physics surrogate:
```python
drag_penalty = (wing_angle * 0.1) + (body_radius * 0.2)
downforce_bonus = (wing_angle * 0.15)
estimated_lap_time = 1.00 + (drag_penalty * 0.01) - (downforce_bonus * 0.005)
```

**Risk:** Model may produce unrealistic or non-optimal results.

### 4. File System Operations (Medium)

- STL files written to `/data` folder
- No cleanup of old files
- No validation of file write success

**Risk:** Disk space exhaustion, permission errors, file corruption.

### 5. Async Task Handling (Medium)

- Celery tasks use Redis as broker/backend
- No retry logic for transient failures
- Progress updates may not reach client

**Risk:** Lost jobs, zombie tasks, memory leaks.

---

## Coverage Goals

| Category | Target | Notes |
|----------|--------|-------|
| Unit Tests | 85% | Core logic coverage |
| Integration Tests | 70% | API and task coverage |
| Overall | 80% | Combined coverage |

---

## Recommended Testing Commands

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/unit/test_geometry.py

# Run with verbose output
pytest -v

# Run only failed tests from last run
pytest --lf
```

---

## Summary of Recommendations

1. **Immediate:** Add pytest and test infrastructure
2. **Short-term:** Implement unit tests for schemas and geometry (highest risk)
3. **Medium-term:** Add API integration tests
4. **Long-term:** Add E2E tests and CI/CD pipeline

The lack of any testing is a critical gap. Given the domain (competition car design), incorrect calculations could result in:
- Wasted 3D printing materials
- Disqualified car designs
- Suboptimal race performance

Implementing the proposed test suite would significantly reduce these risks and improve code quality.
