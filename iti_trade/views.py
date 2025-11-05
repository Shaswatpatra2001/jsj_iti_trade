from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .services import iti_trade_service
from .serializers import (
    TradeSerializer, 
    SkillSerializer, 
    JobOpportunitySerializer,
    SearchJobSerializer
)

# Trade Views
@swagger_auto_schema(
    method='get',
    operation_description="Get all ITI trades",
    responses={
        200: openapi.Response('List of trades', TradeSerializer(many=True)),
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_all_trades(request):
    """Get all ITI trades"""
    try:
        trades = iti_trade_service.get_all_trades()
        return Response({
            'success': True,
            'data': trades,
            'count': len(trades)
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@swagger_auto_schema(
    method='get',
    operation_description="Get trade by ID",
    responses={
        200: openapi.Response('Trade details', TradeSerializer),
        404: 'Trade not found',
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_trade_by_id(request, trade_id):
    """Get trade by ID"""
    try:
        trade = iti_trade_service.get_trade_by_id(trade_id)
        if trade:
            return Response({
                'success': True,
                'data': trade
            })
        else:
            return Response({
                'success': False,
                'error': 'Trade not found'
            }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@swagger_auto_schema(
    method='get',
    operation_description="Get trades by category",
    responses={
        200: openapi.Response('List of trades by category', TradeSerializer(many=True)),
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_trades_by_category(request, category):
    """Get trades by category"""
    try:
        trades = iti_trade_service.get_trades_by_category(category)
        return Response({
            'success': True,
            'data': trades,
            'count': len(trades)
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# Skill Views
@swagger_auto_schema(
    method='get',
    operation_description="Get all skills",
    responses={
        200: openapi.Response('List of skills', SkillSerializer(many=True)),
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_all_skills(request):
    """Get all skills"""
    try:
        skills = iti_trade_service.get_all_skills()
        return Response({
            'success': True,
            'data': skills,
            'count': len(skills)
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@swagger_auto_schema(
    method='get',
    operation_description="Get skills by trade ID",
    responses={
        200: openapi.Response('List of skills for trade', SkillSerializer(many=True)),
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_skills_by_trade(request, trade_id):
    """Get skills by trade ID"""
    try:
        skills = iti_trade_service.get_skills_by_trade(trade_id)
        return Response({
            'success': True,
            'data': skills,
            'count': len(skills)
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# Job Opportunity Views
@swagger_auto_schema(
    method='get',
    operation_description="Get all job opportunities",
    responses={
        200: openapi.Response('List of job opportunities', JobOpportunitySerializer(many=True)),
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_all_job_opportunities(request):
    """Get all job opportunities"""
    try:
        jobs = iti_trade_service.get_all_job_opportunities()
        return Response({
            'success': True,
            'data': jobs,
            'count': len(jobs)
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@swagger_auto_schema(
    method='get',
    operation_description="Get job opportunities by trade ID",
    responses={
        200: openapi.Response('List of job opportunities for trade', JobOpportunitySerializer(many=True)),
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_jobs_by_trade(request, trade_id):
    """Get job opportunities by trade ID"""
    try:
        jobs = iti_trade_service.get_jobs_by_trade(trade_id)
        return Response({
            'success': True,
            'data': jobs,
            'count': len(jobs)
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@swagger_auto_schema(
    method='get',
    operation_description="Get job opportunity by ID",
    responses={
        200: openapi.Response('Job opportunity details', JobOpportunitySerializer),
        404: 'Job not found',
        500: 'Internal server error'
    }
)
@api_view(['GET'])
def get_job_by_id(request, job_id):
    """Get job opportunity by ID"""
    try:
        job = iti_trade_service.get_job_by_id(job_id)
        if job:
            return Response({
                'success': True,
                'data': job
            })
        else:
            return Response({
                'success': False,
                'error': 'Job not found'
            }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@swagger_auto_schema(
    method='post',
    operation_description="Search job opportunities",
    request_body=SearchJobSerializer,
    responses={
        200: openapi.Response('Search results', JobOpportunitySerializer(many=True)),
        400: 'Invalid search parameters',
        500: 'Internal server error'
    }
)
@api_view(['POST'])  # Make sure this decorator specifies POST method
def search_jobs(request):
    """Search job opportunities"""
    try:
        serializer = SearchJobSerializer(data=request.data)
        if serializer.is_valid():
            query = serializer.validated_data['query']
            location = serializer.validated_data.get('location')
            
            jobs = iti_trade_service.search_jobs(query, location)
            return Response({
                'success': True,
                'data': jobs,
                'count': len(jobs),
                'search_query': query,
                'location_filter': location
            })
        else:
            return Response({
                'success': False,
                'error': 'Invalid search parameters',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)