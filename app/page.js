'use client';

import { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Badge } from '@/components/ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Building, FileText, BarChart3, Users, TrendingUp, Home, Plus, LogOut } from 'lucide-react';
import axios from 'axios';

const API_BASE = '/api/proxy';

export default function RealEstateERP() {
  const [currentView, setCurrentView] = useState('login');
  const [user, setUser] = useState(null);
  const [token, setToken] = useState('');
  const [agreements, setAgreements] = useState([]);
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(false);

  // Auth State
  const [authData, setAuthData] = useState({
    email: '',
    password: '',
    full_name: '',
    role: 'Builder'
  });

  // Agreement Form State
  const [agreementForm, setAgreementForm] = useState({
    survey_no: '',
    land_owner: '',
    firm_name: '',
    land_area: '',
    development_period_months: 24,
    possession_status: 'Not Given',
    possession_date: null,
    rent_per_sqft: 2.5,
    free_builtup_area: 0,
    free_carpet_area: 0,
    construction_cost_per_sqft: 2000
  });

  // API Helper
  const api = axios.create({
    baseURL: API_BASE,
    headers: token ? { Authorization: `Bearer ${token}` } : {}
  });

  // Auth Functions
  const handleRegister = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE}/auth/register`, authData);
      setToken(response.data.access_token);
      setUser(response.data.user);
      setCurrentView('dashboard');
      loadDashboard(response.data.access_token);
    } catch (error) {
      alert(error.response?.data?.detail || 'Registration failed');
    }
    setLoading(false);
  };

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE}/auth/login`, {
        email: authData.email,
        password: authData.password
      });
      setToken(response.data.access_token);
      setUser(response.data.user);
      setCurrentView('dashboard');
      loadDashboard(response.data.access_token);
    } catch (error) {
      alert(error.response?.data?.detail || 'Login failed');
    }
    setLoading(false);
  };

  const handleLogout = () => {
    setToken('');
    setUser(null);
    setCurrentView('login');
    setDashboard(null);
    setAgreements([]);
  };

  // Load Dashboard Data
  const loadDashboard = async (authToken) => {
    try {
      const response = await axios.get(`${API_BASE}/dashboard/builder`, {
        headers: { Authorization: `Bearer ${authToken || token}` }
      });
      setDashboard(response.data);
    } catch (error) {
      console.error('Failed to load dashboard:', error);
    }
  };

  // Load Agreements
  const loadAgreements = async () => {
    try {
      const response = await axios.get(`${API_BASE}/agreements/`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setAgreements(response.data);
    } catch (error) {
      console.error('Failed to load agreements:', error);
    }
  };

  // Create Agreement
  const handleCreateAgreement = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      await axios.post(`${API_BASE}/agreements/`, agreementForm, {
        headers: { Authorization: `Bearer ${token}` }
      });
      alert('Agreement created successfully!');
      setCurrentView('agreements');
      loadAgreements();
      loadDashboard();
      // Reset form
      setAgreementForm({
        survey_no: '',
        land_owner: '',
        firm_name: '',
        land_area: '',
        development_period_months: 24,
        possession_status: 'Not Given',
        possession_date: null,
        rent_per_sqft: 2.5,
        free_builtup_area: 0,
        free_carpet_area: 0,
        construction_cost_per_sqft: 2000
      });
    } catch (error) {
      alert(error.response?.data?.detail || 'Failed to create agreement');
    }
    setLoading(false);
  };

  // Format currency
  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(amount);
  };

  // Login/Register View
  if (currentView === 'login' || currentView === 'register') {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center p-4">
        <Card className="w-full max-w-md">
          <CardHeader>
            <div className="flex items-center gap-2 mb-2">
              <Building className="h-8 w-8 text-indigo-600" />
              <h1 className="text-2xl font-bold text-indigo-600">Real Estate ERP</h1>
            </div>
            <CardDescription>Land Development Management System</CardDescription>
          </CardHeader>
          <CardContent>
            <Tabs value={currentView} onValueChange={setCurrentView}>
              <TabsList className="grid w-full grid-cols-2">
                <TabsTrigger value="login">Login</TabsTrigger>
                <TabsTrigger value="register">Register</TabsTrigger>
              </TabsList>
              
              <TabsContent value="login">
                <form onSubmit={handleLogin} className="space-y-4">
                  <div>
                    <Label>Email</Label>
                    <Input
                      type="email"
                      value={authData.email}
                      onChange={(e) => setAuthData({ ...authData, email: e.target.value })}
                      required
                    />
                  </div>
                  <div>
                    <Label>Password</Label>
                    <Input
                      type="password"
                      value={authData.password}
                      onChange={(e) => setAuthData({ ...authData, password: e.target.value })}
                      required
                    />
                  </div>
                  <Button type="submit" className="w-full" disabled={loading}>
                    {loading ? 'Logging in...' : 'Login'}
                  </Button>
                </form>
              </TabsContent>
              
              <TabsContent value="register">
                <form onSubmit={handleRegister} className="space-y-4">
                  <div>
                    <Label>Full Name</Label>
                    <Input
                      value={authData.full_name}
                      onChange={(e) => setAuthData({ ...authData, full_name: e.target.value })}
                      required
                    />
                  </div>
                  <div>
                    <Label>Email</Label>
                    <Input
                      type="email"
                      value={authData.email}
                      onChange={(e) => setAuthData({ ...authData, email: e.target.value })}
                      required
                    />
                  </div>
                  <div>
                    <Label>Password</Label>
                    <Input
                      type="password"
                      value={authData.password}
                      onChange={(e) => setAuthData({ ...authData, password: e.target.value })}
                      required
                    />
                  </div>
                  <div>
                    <Label>Role</Label>
                    <Select value={authData.role} onValueChange={(value) => setAuthData({ ...authData, role: value })}>
                      <SelectTrigger>
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        <SelectItem value="Builder">Builder</SelectItem>
                        <SelectItem value="Owner">Owner</SelectItem>
                      </SelectContent>
                    </Select>
                  </div>
                  <Button type="submit" className="w-full" disabled={loading}>
                    {loading ? 'Registering...' : 'Register'}
                  </Button>
                </form>
              </TabsContent>
            </Tabs>
          </CardContent>
        </Card>
      </div>
    );
  }

  // Main Application View
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center gap-3">
              <Building className="h-8 w-8 text-indigo-600" />
              <div>
                <h1 className="text-xl font-bold text-gray-900">Real Estate ERP</h1>
                <p className="text-sm text-gray-500">{user?.full_name} ({user?.role})</p>
              </div>
            </div>
            <Button onClick={handleLogout} variant="outline">
              <LogOut className="h-4 w-4 mr-2" />
              Logout
            </Button>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <nav className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex gap-4 py-3">
            <Button
              variant={currentView === 'dashboard' ? 'default' : 'ghost'}
              onClick={() => { setCurrentView('dashboard'); loadDashboard(); }}
            >
              <BarChart3 className="h-4 w-4 mr-2" />
              Dashboard
            </Button>
            <Button
              variant={currentView === 'agreements' ? 'default' : 'ghost'}
              onClick={() => { setCurrentView('agreements'); loadAgreements(); }}
            >
              <FileText className="h-4 w-4 mr-2" />
              Agreements
            </Button>
            <Button
              variant={currentView === 'create-agreement' ? 'default' : 'ghost'}
              onClick={() => setCurrentView('create-agreement')}
            >
              <Plus className="h-4 w-4 mr-2" />
              New Agreement
            </Button>
          </div>
        </div>
      </nav>

      {/* Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Dashboard View */}
        {currentView === 'dashboard' && dashboard && (
          <div className="space-y-6">
            <div>
              <h2 className="text-3xl font-bold text-gray-900">Builder Dashboard</h2>
              <p className="text-gray-600 mt-1">Comprehensive overview of your real estate portfolio</p>
            </div>

            {/* Key Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              <Card>
                <CardHeader className="pb-3">
                  <CardDescription>Total Agreements</CardDescription>
                  <CardTitle className="text-3xl">{dashboard.total_agreements}</CardTitle>
                </CardHeader>
              </Card>
              
              <Card>
                <CardHeader className="pb-3">
                  <CardDescription>Land Acquired</CardDescription>
                  <CardTitle className="text-2xl">{dashboard.total_land_acquired?.display}</CardTitle>
                </CardHeader>
              </Card>
              
              <Card>
                <CardHeader className="pb-3">
                  <CardDescription>Free Built-up Committed</CardDescription>
                  <CardTitle className="text-2xl">{dashboard.commitments?.total_free_builtup_sqft.toLocaleString()} sqft</CardTitle>
                </CardHeader>
              </Card>
              
              <Card>
                <CardHeader className="pb-3">
                  <CardDescription>Total Galas</CardDescription>
                  <CardTitle className="text-3xl">{dashboard.inventory?.total_galas || 0}</CardTitle>
                </CardHeader>
              </Card>
            </div>

            {/* Financial Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <Card>
                <CardHeader>
                  <CardTitle>Rent Status</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="flex justify-between items-center">
                    <span className="text-sm text-gray-600">Total Payable</span>
                    <span className="font-bold text-red-600">{formatCurrency(dashboard.rent?.total_payable || 0)}</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-sm text-gray-600">Rent Stopped (Possession Given)</span>
                    <span className="font-bold text-green-600">{formatCurrency(dashboard.rent?.total_stopped || 0)}</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-sm text-gray-600">Active Rent Agreements</span>
                    <Badge>{dashboard.rent?.active_rent_agreements || 0}</Badge>
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle>Possession Status</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div className="flex justify-between items-center">
                    <span className="text-sm text-gray-600">Possession Given</span>
                    <Badge variant="success">{dashboard.possession?.given_count || 0}</Badge>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-sm text-gray-600">Possession Pending</span>
                    <Badge variant="destructive">{dashboard.possession?.pending_count || 0}</Badge>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-sm text-gray-600">Completion Rate</span>
                    <span className="font-bold">{dashboard.possession?.given_percentage || 0}%</span>
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Inventory */}
            <Card>
              <CardHeader>
                <CardTitle>Inventory Overview</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                  <div>
                    <p className="text-sm text-gray-600">Builder Galas</p>
                    <p className="text-2xl font-bold text-indigo-600">{dashboard.inventory?.builder_galas || 0}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Owner Galas</p>
                    <p className="text-2xl font-bold text-green-600">{dashboard.inventory?.owner_galas || 0}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Builder Area</p>
                    <p className="text-xl font-bold">{(dashboard.inventory?.builder_saleable_area_sqft || 0).toLocaleString()} sqft</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Owner Allocated</p>
                    <p className="text-xl font-bold">{(dashboard.inventory?.owner_allocated_area_sqft || 0).toLocaleString()} sqft</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        )}

        {/* Agreements List View */}
        {currentView === 'agreements' && (
          <div className="space-y-6">
            <div className="flex justify-between items-center">
              <div>
                <h2 className="text-3xl font-bold text-gray-900">Agreements</h2>
                <p className="text-gray-600 mt-1">All land development agreements</p>
              </div>
              <Button onClick={() => setCurrentView('create-agreement')}>
                <Plus className="h-4 w-4 mr-2" />
                New Agreement
              </Button>
            </div>

            <Card>
              <CardContent className="p-0">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Survey No</TableHead>
                      <TableHead>Owner</TableHead>
                      <TableHead>Land Area</TableHead>
                      <TableHead>Free BU</TableHead>
                      <TableHead>Rent</TableHead>
                      <TableHead>Possession</TableHead>
                      <TableHead>Value</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {agreements.length === 0 ? (
                      <TableRow>
                        <TableCell colSpan={7} className="text-center text-gray-500 py-8">
                          No agreements found. Create your first agreement!
                        </TableCell>
                      </TableRow>
                    ) : (
                      agreements.map((agreement) => (
                        <TableRow key={agreement.id}>
                          <TableCell className="font-medium">{agreement.survey_no}</TableCell>
                          <TableCell>{agreement.land_owner}</TableCell>
                          <TableCell>{agreement.land_area}</TableCell>
                          <TableCell>{agreement.free_builtup_area.toLocaleString()} sqft</TableCell>
                          <TableCell>{formatCurrency(agreement.total_rent)}</TableCell>
                          <TableCell>
                            <Badge variant={agreement.possession_status === 'Given' ? 'success' : 'destructive'}>
                              {agreement.possession_status}
                            </Badge>
                          </TableCell>
                          <TableCell className="font-bold">{formatCurrency(agreement.agreement_value)}</TableCell>
                        </TableRow>
                      ))
                    )}
                  </TableBody>
                </Table>
              </CardContent>
            </Card>
          </div>
        )}

        {/* Create Agreement View */}
        {currentView === 'create-agreement' && (
          <div className="space-y-6">
            <div>
              <h2 className="text-3xl font-bold text-gray-900">Create New Agreement</h2>
              <p className="text-gray-600 mt-1">All financial calculations will be done automatically</p>
            </div>

            <form onSubmit={handleCreateAgreement}>
              <Card>
                <CardHeader>
                  <CardTitle>Agreement Details</CardTitle>
                  <CardDescription>Enter land owner and development terms</CardDescription>
                </CardHeader>
                <CardContent className="space-y-6">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div>
                      <Label>Survey Number *</Label>
                      <Input
                        value={agreementForm.survey_no}
                        onChange={(e) => setAgreementForm({ ...agreementForm, survey_no: e.target.value })}
                        placeholder="e.g., 123/A"
                        required
                      />
                    </div>
                    <div>
                      <Label>Land Owner Name *</Label>
                      <Input
                        value={agreementForm.land_owner}
                        onChange={(e) => setAgreementForm({ ...agreementForm, land_owner: e.target.value })}
                        placeholder="e.g., Mr. Sharma"
                        required
                      />
                    </div>
                    <div>
                      <Label>Firm Name (Optional)</Label>
                      <Input
                        value={agreementForm.firm_name}
                        onChange={(e) => setAgreementForm({ ...agreementForm, firm_name: e.target.value })}
                        placeholder="e.g., Sharma Developers"
                      />
                    </div>
                    <div>
                      <Label>Land Area *</Label>
                      <Input
                        value={agreementForm.land_area}
                        onChange={(e) => setAgreementForm({ ...agreementForm, land_area: e.target.value })}
                        placeholder="e.g., 2 acres 15 guntas"
                        required
                      />
                      <p className="text-xs text-gray-500 mt-1">Format: "X acres Y guntas" or "X guntas"</p>
                    </div>
                    <div>
                      <Label>Development Period (Months) *</Label>
                      <Input
                        type="number"
                        value={agreementForm.development_period_months}
                        onChange={(e) => setAgreementForm({ ...agreementForm, development_period_months: parseInt(e.target.value) })}
                        required
                      />
                    </div>
                    <div>
                      <Label>Possession Status *</Label>
                      <Select
                        value={agreementForm.possession_status}
                        onValueChange={(value) => setAgreementForm({ ...agreementForm, possession_status: value })}
                      >
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="Given">Given</SelectItem>
                          <SelectItem value="Not Given">Not Given</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>
                  </div>

                  <div className="border-t pt-6">
                    <h3 className="font-semibold text-lg mb-4">Financial Terms</h3>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div>
                        <Label>Rent per Sqft (₹) *</Label>
                        <Input
                          type="number"
                          step="0.1"
                          value={agreementForm.rent_per_sqft}
                          onChange={(e) => setAgreementForm({ ...agreementForm, rent_per_sqft: parseFloat(e.target.value) })}
                          required
                        />
                      </div>
                      <div>
                        <Label>Construction Cost per Sqft (₹) *</Label>
                        <Input
                          type="number"
                          value={agreementForm.construction_cost_per_sqft}
                          onChange={(e) => setAgreementForm({ ...agreementForm, construction_cost_per_sqft: parseFloat(e.target.value) })}
                          required
                        />
                      </div>
                      <div>
                        <Label>Free Built-up Area (sqft) *</Label>
                        <Input
                          type="number"
                          value={agreementForm.free_builtup_area}
                          onChange={(e) => setAgreementForm({ ...agreementForm, free_builtup_area: parseFloat(e.target.value) })}
                          required
                        />
                      </div>
                      <div>
                        <Label>Free Carpet Area (sqft) *</Label>
                        <Input
                          type="number"
                          value={agreementForm.free_carpet_area}
                          onChange={(e) => setAgreementForm({ ...agreementForm, free_carpet_area: parseFloat(e.target.value) })}
                          required
                        />
                      </div>
                    </div>
                  </div>

                  <div className="bg-indigo-50 border border-indigo-200 rounded-lg p-4">
                    <h4 className="font-semibold text-indigo-900 mb-2">✨ Automatic Calculations</h4>
                    <p className="text-sm text-indigo-700">
                      The system will automatically calculate:
                      Development End Date, Rent Months, Total Rent, Agreement Value, 
                      Deposit, Stamp Duty, Registration Fees, Legal & Handling Charges, 
                      and Real Value per Acre.
                    </p>
                  </div>

                  <div className="flex gap-4">
                    <Button type="submit" disabled={loading}>
                      {loading ? 'Creating...' : 'Create Agreement'}
                    </Button>
                    <Button type="button" variant="outline" onClick={() => setCurrentView('agreements')}>
                      Cancel
                    </Button>
                  </div>
                </CardContent>
              </Card>
            </form>
          </div>
        )}
      </main>
    </div>
  );
}
