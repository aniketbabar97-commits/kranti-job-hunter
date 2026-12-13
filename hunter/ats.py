"""ATS-style keyword check: which of the posting's hard skills does the draft CV/letter actually contain?"""
import json
import re

SKILLS = ["sap commerce", "hybris", "commerce cloud", "ccv2", "spartacus", "composable storefront", "occ", "impex",
          "flexiblesearch", "backoffice", "solr", "java", "spring", "spring boot", "microservices", "rest", "soap",
          "angular", "typescript", "javascript", "docker", "kubernetes", "jenkins", "ci/cd", "git", "sql", "groovy",
          "junit", "promotions", "order management", "oms", "pim", "erp", "sap s/4hana", "s/4hana", "cpi", "b2b", "b2c",
          "headless", "pwa", "agile", "scrum", "jira", "aws", "azure", "gcp", "kafka", "graphql", "cronjob", "hotfolder"]


def _has(text, kw):
    return re.search(r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])", text) is not None


def check(posting, draft):
    """Returns (score 0-100, missing keywords). Only skills named in the posting count."""
    p, d = (posting or "").lower(), (draft if isinstance(draft, str) else json.dumps(draft, ensure_ascii=False)).lower()
    want = [k for k in SKILLS if _has(p, k)]
    if not want:
        return 100, []
    miss = [k for k in want if not _has(d, k)]
    return round(100 * (len(want) - len(miss)) / len(want)), miss
