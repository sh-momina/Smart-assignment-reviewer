from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Annotated, List, Optional
from langchain_core.prompts import PromptTemplate
from prompt import prompt
from langchain_core.output_parsers import PydanticOutputParser
from embeddings import generate_embeddings_simple

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

class structured_output(BaseModel):
    question : Annotated[str, Field(
        ...,
        description="""Only extract questions that explicitly start with 'Q:'. 
        Ignore rhetorical or embedded questions inside answers. 
        Keep the question text exactly as written in the document."""
    )]

    answer : Annotated[str, Field(
        ...,
        description="""Only extract the text that directly follows each 'A:' marker as the full answer. 
        Preserve all formatting (bullet points, paragraphs, references). and make sure to extract the exact answers, you donot have to make any changes or format it
        Do not split one answer into multiple items, even if it contains multiple sections or bullet points. 
        The entire answer block belongs to the corresponding question.
        and make sure that the number of answersv must be equal to the number of questions extracted"""
    )]

class qA_pair(BaseModel):
    pair : List[structured_output]

    
class ai_responce(BaseModel):
    score: float = Field(
        ...,
        description="Numerical score from 0 to 10 representing the evaluation result."
    )
    strengths: List[str] = Field(
        ...,
        description="List of specific strengths identified in the user's answer."
    )
    recommendations: Optional[List[str]] = Field(
        ...,
        description="List of recommendations for improving the user's answer."
    )
    missing_concepts: Optional[List[str]] = Field(
        default=None,
        description="Key concepts missing from the user's answer, if there are any"
    )
    alternative_perspectives: Optional[List[str]] = Field(
        default=None,
        description="Alternative valid perspectives recognized in the answer, if any."
    )
    overall_feedback: str = Field(
        ...,
        description="A holistic narrative explanation of the assessment and scoring."
    )
    
parser = PydanticOutputParser(pydantic_object=ai_responce)
    
prompt = PromptTemplate(
    template=prompt,
    input_variables=["actual_data", "user_data", "actual_data_embeddings", "user_data_embeddings"],
    partial_variables={"format_instructions" : parser.get_format_instructions()}
)

chain = prompt | model | parser
    
def get_output(data):
    
    structure_model = model.with_structured_output(qA_pair, method="function_calling")

    result = structure_model.invoke(data)
    
    return result


def get_model_output(user_data, actual_data):

    result = chain.invoke({
        "actual_data" : actual_data,
        "user_data" : user_data
        # "actual_data_embeddings" : generate_embeddings_simple(actual_data),
        # "user_data_embeddings" : user_data_embedding
        
    })
    
    return result